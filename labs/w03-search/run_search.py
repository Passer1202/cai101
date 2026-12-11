"""Run public checks, grading or a maze demonstration in one CS188 environment."""

import argparse
import os
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
sys.path.insert(1, str(ROOT.parent))
from upstream import prepare

URL = "https://inst.eecs.berkeley.edu/~cs188/fa24/assets/projects/search.zip"
QUESTION_MODES = ("q1", "q2", "q3", "q4")
AGENT_MODES = ("dfs", "bfs", "ucs", "astar")
BRIDGE_MARKER = "# CAI101: tracked student tasks for Q1-Q4."


def configure(directory):
    search = directory / "search.py"
    if BRIDGE_MARKER in search.read_text(encoding="utf-8"):
        return
    # Add or upgrade the bridge in place, preserving edits from older versions.
    with search.open("a", encoding="utf-8") as source:
        source.write(
            f"\n{BRIDGE_MARKER}\n"
            "from search_tasks import depthFirstSearch, breadthFirstSearch\n"
            "from search_optional import uniformCostSearch, aStarSearch\n"
            "dfs, bfs = depthFirstSearch, breadthFirstSearch\n"
            "ucs, astar = uniformCostSearch, aStarSearch\n"
        )


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("mode", choices=("test", "compare", *QUESTION_MODES, *AGENT_MODES))
    parser.add_argument("--layout", default="mediumMaze")
    args = parser.parse_args()
    directory = prepare(ROOT, URL, "pacman.py")
    configure(directory)
    env = dict(os.environ)
    env["PYTHONPATH"] = str(ROOT)
    if args.mode == "test":
        commands = [["-m", "unittest", "-v", "test_lab"]]
    elif args.mode in QUESTION_MODES:
        commands = [["autograder.py", "-q", args.mode, "--no-graphics"]]
    elif args.mode == "compare":
        commands = [
            ["pacman.py", "-l", args.layout, "-p", "SearchAgent", "-a", f"fn={fn}", "-q"]
            for fn in ("dfs", "bfs")
        ]
    else:
        agent = f"fn={args.mode}"
        if args.mode == "astar":
            agent += ",heuristic=manhattanHeuristic"
        commands = [["pacman.py", "-l", args.layout, "-p", "SearchAgent", "-a", agent]]
    for command in commands:
        subprocess.run([sys.executable, *command], cwd=directory, env=env, check=True)


if __name__ == "__main__":
    main()
