"""Assemble navigation and student downloads as part of the static build."""

import io
from pathlib import Path
import zipfile

from markdown.extensions.toc import slugify
from mkdocs.structure.files import File

ROOT = Path(__file__).resolve().parents[1]
SECTIONS = {"lecture": "讲义", "reading": "学习资料", "lab": "实验手册"}
DOWNLOAD_SUFFIXES = {".py", ".md", ".ipynb"}
UPSTREAM_LABS = {"w01-tictactoe", "w03-search", "w06-nim"}
LAB_REQUIREMENTS = {
    "w01-tictactoe": ("requirements-base.txt",),
    "w04-w05-traffic": ("requirements-notebook.txt", "requirements-ai.txt"),
    "w07-micrograd": ("requirements-notebook.txt",),
    "w08-makemore": ("requirements-notebook.txt",),
}


def on_files(files, config):
    for folder in dict.fromkeys(week[3] for week in config.extra["weeks"]):
        archive = io.BytesIO()
        with zipfile.ZipFile(archive, "w", zipfile.ZIP_DEFLATED) as output:
            if folder in UPSTREAM_LABS:
                output.write(ROOT / "labs/upstream.py", f"{folder}/upstream.py")
            for name in LAB_REQUIREMENTS.get(folder, ()):
                output.write(ROOT / name, f"{folder}/{name}")
            for path in sorted((ROOT / "labs" / folder).iterdir()):
                if path.is_file() and path.suffix in DOWNLOAD_SUFFIXES:
                    name = f"{folder}/{path.name}"
                    if path.name == "README.md" and config.site_url:
                        markdown = path.read_text(encoding="utf-8")
                        for number in range(1, 9):
                            source = f"../../docs/weeks/w{number:02}/lab.md"
                            target = f"{config.site_url.rstrip('/')}/weeks/w{number:02}/lab/"
                            markdown = markdown.replace(source, target)
                        output.writestr(name, markdown)
                    else:
                        output.write(path, name)
        files.append(File.generated(config, f"downloads/{folder}.zip", content=archive.getvalue()))
    return files


def on_page_markdown(markdown, page, config, **kwargs):
    weeks = config.extra["weeks"]
    if page.file.src_uri == "index.md":
        rows = ["| 周次 | 主题 | 项目 | 学时 | 材料 |", "|---|---|---|---:|---|"]
        for number, (title, project, hours, folder) in enumerate(weeks, 1):
            prefix = f"weeks/w{number:02}"
            links = [f"[{label}]({prefix}/{key}.md)" for key, label in SECTIONS.items()]
            links.append(f"[代码](downloads/{folder}.zip)")
            rows.append(f"| W{number} | {title} | {project} | {hours} | {' · '.join(links)} |")
        repo = config.extra.get("repository")
        entry = f"- [课程仓库]({repo})" if repo else ""
        return markdown.replace("<!-- repository -->", entry).replace("<!-- weeks -->", "\n".join(rows))
    parts = page.file.src_uri.split("/")
    if len(parts) != 3 or parts[0] != "weeks":
        return markdown
    number = int(parts[1][1:])
    current = Path(parts[2]).stem
    title = f"W{number} {weeks[number - 1][0]} · {SECTIONS[current]}"
    page.meta["title"] = title
    heading, _, body = markdown.partition("\n")
    # Keep existing heading permalinks when the displayed title changes.
    anchor = slugify(heading.removeprefix("# "), "-")
    markdown = f"# {title} {{#{anchor}}}\n{body}"
    links = ["[课程首页](../../index.md)"]
    links.extend(
        f"**{label}**" if key == current else f"[{label}]({key}.md)"
        for key, label in SECTIONS.items()
    )
    traversal = []
    if number > 1:
        traversal.append(f"[← W{number - 1} {weeks[number - 2][0]}](../w{number - 1:02}/lecture.md)")
    if number < len(weeks):
        traversal.append(f"[W{number + 1} {weeks[number][0]} →](../w{number + 1:02}/lecture.md)")
    return " · ".join(links) + "\n\n" + markdown + "\n\n---\n\n" + " · ".join(traversal) + "\n"
