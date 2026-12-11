"""Use official CS50 gameplay and self-play with a CAI101 strategy."""

import argparse
from contextlib import redirect_stdout
import importlib.util
import os
from pathlib import Path
import random
import sys

from nim_ai import NimAI

ROOT = Path(__file__).resolve().parent
sys.path.insert(1, str(ROOT.parent))
from upstream import prepare

URL = "https://cdn.cs50.net/ai/2023/x/projects/4/nim.zip"


def framework():
    source = prepare(ROOT, URL, "nim.py") / "nim.py"
    spec = importlib.util.spec_from_file_location("cs50_nim", source)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    module.NimAI = NimAI
    return module


def score(game_type, agent, games, seed):
    """Evaluate without exploration; agent tie-breaking and opponent draws are independent."""
    original_state = random.getstate()
    opponent_rng = random.Random(seed)
    try:
        # Student policies may use the module-level RNG to break greedy ties.
        random.seed(f"nim-eval-agent:{seed}")
        wins = [0, 0]
        for game_index in range(games):
            game = game_type()
            agent_side = game_index % 2
            while game.winner is None:
                state = game.piles.copy()
                if game.player == agent_side:
                    action = agent.choose_action(state, epsilon=False)
                else:
                    action = opponent_rng.choice(sorted(game.available_actions(state)))
                game.move(action)
            wins[agent_side] += game.winner == agent_side
        return wins
    finally:
        random.setstate(original_state)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--train", type=int, default=3000)
    parser.add_argument("--games", type=int, default=200)
    parser.add_argument("--seed", type=int, default=101)
    args = parser.parse_args()
    if args.games <= 0 or args.games % 2 or args.train <= 0:
        parser.error("games must be positive and even, and train must be positive")
    module = framework()
    before = score(module.Nim, NimAI(), args.games, args.seed)
    with open(os.devnull, "w") as sink, redirect_stdout(sink):
        random.seed(args.seed)
        agent = module.train(args.train)
    after = score(module.Nim, agent, args.games, args.seed)
    print(f"seed={args.seed}; trained={args.train}; games={args.games}; "
          f"games per side={args.games // 2}; exploration disabled")
    print(f"Before: {sum(before)}/{args.games}, by side={before}")
    print(f"After:  {sum(after)}/{args.games}, by side={after}, Q entries={len(agent.q)}")


if __name__ == "__main__":
    main()
