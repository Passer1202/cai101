"""Fetch a versioned course distribution into a disposable local directory."""

from pathlib import Path
from tempfile import TemporaryDirectory
from urllib.request import urlretrieve
from zipfile import BadZipFile, ZipFile


def prepare(root, url, entry, configure=None):
    target = root / "upstream"
    if (target / entry).is_file():
        return target
    if target.exists():
        raise SystemExit(f"{target.name} is incomplete. Rename it and rerun.")
    local_zip = root / Path(url).name
    with TemporaryDirectory(dir=root) as temporary:
        staging = Path(temporary)
        try:
            archive = local_zip if local_zip.is_file() else staging / "source.zip"
            if not local_zip.is_file():
                urlretrieve(url, archive)
            unpacked = staging / "extracted"
            with ZipFile(archive) as bundle:
                for name in bundle.namelist():
                    if not (unpacked / name).resolve().is_relative_to(unpacked.resolve()):
                        raise ValueError(f"Unsafe archive member: {name}")
                bundle.extractall(unpacked)
            (launcher,) = unpacked.rglob(entry)
            if configure is not None:
                configure(launcher.parent)
            launcher.parent.rename(target)
        except (OSError, BadZipFile, ValueError) as error:
            raise SystemExit(
                f"Could not prepare upstream: {error}\n"
                f"Download {url} in a browser as {local_zip.name}, place it next to this script and rerun."
            ) from error
    return target
