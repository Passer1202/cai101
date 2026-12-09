"""Retrieve and identify the exact Makemore training corpus."""

from hashlib import sha256
import io
from pathlib import Path
from urllib.request import urlopen
from zipfile import BadZipFile, ZipFile

VERSION = "8f79bd0126eaef5eb82d346c9f85ae20ea1c476a"
HASH = "0a30b5557f192f32ab962680889aac5f6fda0f4cecf40a6d0b5694f58ea8cc4d"
RAW = f"https://raw.githubusercontent.com/karpathy/makemore/{VERSION}/names.txt"
ARCHIVE = f"https://codeload.github.com/karpathy/makemore/zip/{VERSION}"
DATA = Path(__file__).resolve().parent / "data" / "names.txt"


def fetch(url):
    with urlopen(url, timeout=20) as response:
        return response.read()


def read_names():
    if DATA.is_file():
        content = DATA.read_bytes()
    else:
        try:
            content = fetch(RAW)
        except OSError:
            try:
                with ZipFile(io.BytesIO(fetch(ARCHIVE))) as source:
                    content = source.read(f"makemore-{VERSION}/names.txt")
            except (OSError, KeyError, BadZipFile) as error:
                raise RuntimeError(f"Download {RAW} and place names.txt in data/") from error
    if sha256(content).hexdigest() != HASH:
        raise ValueError(f"names.txt differs from the course version. Download the raw file at {RAW}.")
    if not DATA.exists():
        DATA.parent.mkdir(exist_ok=True)
        DATA.write_bytes(content)
    return content.decode("utf-8").splitlines()


def heatmap(matrix, chars):
    import matplotlib.pyplot as plt

    fig, ax = plt.subplots(figsize=(8, 7))
    graphic = ax.imshow(matrix, cmap="Blues")
    ticks = list(range(len(chars)))
    ax.set_xticks(ticks, chars)
    ax.set_yticks(ticks, chars)
    ax.set_xlabel("next character")
    ax.set_ylabel("previous character")
    fig.colorbar(graphic, ax=ax)
    fig.tight_layout()
    return fig
