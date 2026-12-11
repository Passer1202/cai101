"""Lightweight checks for static packaging and the untouched student version."""

from html.parser import HTMLParser
import json
from pathlib import Path
from urllib.parse import unquote, urlsplit
from xml.etree import ElementTree
from zipfile import ZipFile

from yaml import safe_load

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "site"


class Document(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = set()
        self.ids = set()
        self.figures = []
        self.labels = {"title": "", "h1": ""}
        self.active_label = None

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if "id" in attrs:
            self.ids.add(attrs["id"])
        for name in ("href", "src"):
            if attrs.get(name):
                self.links.add(attrs[name])
        if tag == "img" and "teaching-figure" in attrs.get("class", "").split():
            self.figures.append((attrs.get("src"), attrs.get("alt")))
        if tag in self.labels:
            self.active_label = tag

    def handle_endtag(self, tag):
        if tag == self.active_label:
            self.active_label = None

    def handle_data(self, data):
        if self.active_label:
            self.labels[self.active_label] += data


def inspect_site(config):
    pages = {}
    for page in SITE.rglob("*.html"):
        data = Document()
        data.feed(page.read_text(encoding="utf-8"))
        pages[page.resolve()] = data
    assert len(pages) == 28, f"Expected 27 course pages and a 404 page, found {len(pages)}"
    sections = {"lecture": "讲义", "reading": "学习资料", "lab": "实验手册"}
    for number, (topic, *_) in enumerate(config["extra"]["weeks"], 1):
        for name, label in sections.items():
            path = SITE / f"weeks/w{number:02}/{name}/index.html"
            heading = f"W{number} {topic} · {label}"
            assert pages[path.resolve()].labels == {
                "h1": heading,
                "title": f"{heading} - {config['site_name']}",
            }, (path, pages[path.resolve()].labels)
            if name == "lecture":
                assert pages[path.resolve()].figures, f"Missing teaching figure: {path}"
    checked = 0
    for page, document in pages.items():
        # MkDocs renders 404.html with a site root base, unlike ordinary pages.
        if page.name == "404.html":
            continue
        for source, alt in document.figures:
            assert source and alt, (page, source, alt)
            url = urlsplit(source)
            assert not (url.scheme or url.netloc), (page, source)
            asset = (page.parent / unquote(url.path)).resolve()
            assert asset.is_relative_to(SITE.resolve()), (page, source)
            if asset.suffix == ".svg":
                image = ElementTree.parse(asset).getroot()
                assert image.tag == "{http://www.w3.org/2000/svg}svg" and image.get("viewBox")
                for label_tag in ("title", "desc"):
                    assert image.findtext(f"{{http://www.w3.org/2000/svg}}{label_tag}"), (source, label_tag)
            else:
                assert asset.suffix == ".png", (page, source)
                with asset.open("rb") as image:
                    assert image.read(8) == b"\x89PNG\r\n\x1a\n", (page, source)
        for link in document.links:
            url = urlsplit(link)
            if url.scheme or url.netloc:
                continue
            assert not url.path.startswith("/"), (page, link, "breaks subpath deployment")
            target = (page.parent / unquote(url.path)).resolve() if url.path else page
            if target.is_dir():
                target /= "index.html"
            assert target.is_relative_to(SITE.resolve()) and target.is_file(), (page, link, target)
            if url.fragment and target in pages:
                assert unquote(url.fragment) in pages[target].ids, (page, link, "missing anchor")
            checked += 1
    print(f"{len(pages)} HTML files, {checked} local link/asset references checked")


def inspect_student_files(config):
    downloads = sorted((SITE / "downloads").glob("*.zip"))
    assert len(downloads) == 7, downloads
    count = 0
    for archive in downloads:
        with ZipFile(archive) as bundle:
            directory = ROOT / "labs" / archive.stem
            samples = set(bundle.namelist())
            expected = {f"{archive.stem}/{path.name}" for path in directory.iterdir()
                        if path.is_file() and path.suffix in {".py", ".md", ".ipynb"}}
            assert expected <= samples, (archive, expected - samples)
            for name in expected:
                path = directory / Path(name).name
                packed = bundle.read(name)
                if path.name == "README.md":
                    # The ZIP links to the published manual because it ships without docs/.
                    actual = packed.decode("utf-8")
                    site_url = config["site_url"].rstrip("/")
                    for number in range(1, 9):
                        actual = actual.replace(f"{site_url}/weeks/w{number:02}/lab/",
                                                f"../../docs/weeks/w{number:02}/lab.md")
                    assert actual == path.read_text(encoding="utf-8"), (archive, name)
                else:
                    assert packed == path.read_bytes(), (archive, name)
            assert all(Path(name).suffix in {".py", ".ipynb", ".md", ".txt"} for name in samples)
            assert not any("/data/" in name or "/runs/" in name for name in samples)
            for name in samples:
                if name.endswith(".py"):
                    compile(bundle.read(name), name, "exec")
                if name.endswith(".ipynb"):
                    notebook = json.loads(bundle.read(name))
                    assert notebook["nbformat"] == 4 and notebook["metadata"]["kernelspec"]["name"]
                    for cell in notebook["cells"]:
                        if cell["cell_type"] == "code":
                            assert cell["execution_count"] is None and not cell["outputs"], name
                            compile("".join(cell["source"]), name, "exec")
                    count += 1
            assert any(b"raise NotImplementedError" in bundle.read(name) for name in samples
                       if name.endswith((".py", ".ipynb"))), archive
    print(f"{len(downloads)} student archives and {count} clean notebooks checked")


if __name__ == "__main__":
    config = safe_load((ROOT / "mkdocs.yml").read_text(encoding="utf-8"))
    inspect_site(config)
    inspect_student_files(config)
