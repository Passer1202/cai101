"""Launch the original CS50 GUI with the local student module."""

import os
from pathlib import Path
import runpy
import sys

sys.path.insert(1, str(Path(__file__).resolve().parents[1]))
from upstream import prepare

if __name__ == "__main__":
    directory = prepare(
        Path(__file__).resolve().parent,
        "https://cdn.cs50.net/ai/2023/x/projects/0/tictactoe.zip",
        "runner.py",
    )
    os.chdir(directory)
    runpy.run_path(str(directory / "runner.py"), run_name="__main__")
