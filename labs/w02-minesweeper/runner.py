"""Play one reproducible round and report the decisions the agent made."""

import argparse
import random

from minesweeper import MinesweeperAI, neighbors


def play(seed):
    rng = random.Random(seed)
    ai = MinesweeperAI(height=6, width=6, seed=seed)
    start = (0, 0)
    mines = set(rng.sample(sorted(ai.cells - {start}), 6))
    cell = start
    reason = "initial reveal"
    while cell is not None and len(ai.moves_made) < len(ai.cells) - len(mines):
        if cell in mines:
            print(f"{reason}: {cell} hit a mine; {len(ai.moves_made)} safe cells revealed.")
            return
        clue = len(neighbors(cell, ai.height, ai.width) & mines)
        print(f"{reason}: {cell}, clue={clue}")
        ai.add_knowledge(cell, clue)
        cell = ai.make_safe_move()
        reason = "known safe"
        if cell is None:
            cell = ai.make_random_move()
            reason = "random fallback"
    print(f"Revealed {len(ai.moves_made)}/{len(ai.cells) - len(mines)} safe cells.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--seed", type=int, default=101)
    play(parser.parse_args().seed)
