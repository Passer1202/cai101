"""Prepare Berkeley Pacman once, then run grading or a maze demonstration."""

import argparse
import os
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
sys.path.insert(1, str(ROOT.parent))
from upstream import prepare

URL = "https://inst.eecs.berkeley.edu/~cs188/fa24/assets/projects/search.zip"


def configure(directory):
    with (directory / "search.py").open("a", encoding="utf-8") as source:
        source.write(
            "\n# CAI101: use local student tasks for Q1 and Q2.\n"
            "from search_tasks import depthFirstSearch, breadthFirstSearch\n"
            "dfs, bfs = depthFirstSearch, breadthFirstSearch\n"
        )


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("mode", choices=["q1", "q2", "compare", "dfs", "bfs"])
    parser.add_argument("--layout", default="mediumMaze")
    args = parser.parse_args()
    directory = prepare(ROOT, URL, "pacman.py", configure)
    env = dict(os.environ)
    env["PYTHONPATH"] = str(ROOT) + os.pathsep + env.get("PYTHONPATH", "")
    if args.mode in {"q1", "q2"}:
        commands = [["autograder.py", "-q", args.mode, "--no-graphics"]]
    elif args.mode == "compare":
        commands = [
            ["pacman.py", "-l", args.layout, "-p", "SearchAgent", "-a", f"fn={fn}", "-q"]
            for fn in ("dfs", "bfs")
        ]
    else:
        commands = [["pacman.py", "-l", args.layout, "-p", "SearchAgent", "-a", f"fn={args.mode}"]]
    for command in commands:
        subprocess.run([sys.executable, *command], cwd=directory, env=env, check=True)


if __name__ == "__main__":
    main()
