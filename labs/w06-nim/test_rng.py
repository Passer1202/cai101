"""Regression checks for the runner, using a one-turn test game."""

from contextlib import redirect_stdout
import io
import random
from types import SimpleNamespace
import unittest
from unittest.mock import patch

import run_nim


class OneTurnGame:
    def __init__(self):
        self.piles = [2]
        self.player = 0
        self.winner = None

    def available_actions(self, state):
        return {(0, 1), (0, 2)}

    def move(self, action):
        self.winner = action[1] - 1


class RandomTieAgent:
    def __init__(self):
        self.q = {((2,), (0, 1)): 0, ((2,), (0, 2)): 0}

    def choose_action(self, state, epsilon=True):
        if epsilon:
            raise AssertionError("evaluation must disable exploration")
        return random.choice(sorted(action for _, action in self.q))


class W06RunnerRNG(unittest.TestCase):
    def setUp(self):
        self.addCleanup(random.setstate, random.getstate())

    def test_score_is_seeded_and_restores_rng(self):
        agent = RandomTieAgent()
        expected_q = agent.q.copy()
        results = []
        for ambient_seed in (42, 99):
            random.seed(ambient_seed)
            expected_state = random.getstate()
            results.append(run_nim.score(OneTurnGame, agent, games=20, seed=101))
            self.assertEqual(random.getstate(), expected_state)
            self.assertEqual(agent.q, expected_q)
        self.assertEqual(results[0], results[1])

    def test_train_draws_are_independent_of_evaluation_games(self):
        draws = []

        def train(rounds):
            draws.extend(random.random() for _ in range(rounds))
            return RandomTieAgent()

        framework = SimpleNamespace(Nim=OneTurnGame, train=train)
        for games in (4, 200):
            random.seed(games)
            argv = ["run_nim.py", "--train", "1", "--games", str(games), "--seed", "101"]
            with (
                patch.object(run_nim, "framework", return_value=framework),
                patch.object(run_nim, "NimAI", RandomTieAgent),
                patch("sys.argv", argv),
                redirect_stdout(io.StringIO()),
            ):
                run_nim.main()
        self.assertEqual(draws, [random.Random(101).random()] * 2)
