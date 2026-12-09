"""Lightweight checks for static packaging and the untouched student version."""

from html.parser import HTMLParser
import json
from pathlib import Path
from urllib.parse import unquote, urlsplit
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "site"


class Document(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = set()
        self.ids = set()

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if "id" in attrs:
            self.ids.add(attrs["id"])
        for name in ("href", "src"):
            if attrs.get(name):
                self.links.add(attrs[name])


def inspect_site():
    pages = {}
    for page in SITE.rglob("*.html"):
        data = Document()
        data.feed(page.read_text(encoding="utf-8"))
        pages[page.resolve()] = data
    assert len(pages) == 28, f"Expected 27 course pages and a 404 page, found {len(pages)}"
    for number in range(1, 9):
        for name in ("lecture", "reading", "lab"):
            assert (SITE / f"weeks/w{number:02}/{name}/index.html").is_file()
    checked = 0
    for page, document in pages.items():
        # MkDocs renders 404.html with a site root base, unlike ordinary pages.
        if page.name == "404.html":
            continue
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


def inspect_student_files():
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
    inspect_site()
    inspect_student_files()
