import unittest

import tictactoe as game


class W01(unittest.TestCase):
    def test_t1_state(self):
        self.assertEqual(game.player(game.initial_state()), game.X)
        self.assertEqual(game.player([["X", None, None], [None]*3, [None]*3]), game.O)
        won = [["O", "X", "X"], [None, "O", None], ["X", None, "O"]]
        self.assertEqual(game.winner(won), "O")
        self.assertTrue(game.terminal(won))
        self.assertEqual(game.utility(won), -1)
        draw = [["X", "O", "X"], ["X", "O", "O"], ["O", "X", "X"]]
        self.assertTrue(game.terminal(draw))
        self.assertEqual(game.utility(draw), 0)

    def test_t2_copy(self):
        board = game.initial_state()
        self.assertEqual(len(game.actions(board)), 9)
        updated = game.result(board, (1, 1))
        self.assertIsNone(board[1][1])
        self.assertEqual(updated[1][1], "X")
        self.assertEqual(len(game.actions(updated)), 8)
        with self.assertRaises(ValueError):
            game.result(updated, (1, 1))
        self.assertEqual(game.actions([["X", "X", "X"], ["O", "O", None], [None]*3]), set())

    def test_t3_decisions(self):
        cases = [
            ([["X", "X", None], ["O", "O", None], [None]*3], {(0, 2)}),
            ([["X", "X", None], [None, "O", None], [None]*3], {(0, 2)}),
            ([["X", "O", "X"], ["X", "O", "O"], ["O", "X", None]], {(2, 2)}),
        ]
        for board, optimal in cases:
            with self.subTest(board=board):
                self.assertIn(game.minimax(board), optimal)
        self.assertIsNone(game.minimax([["X", "O", "X"], ["X", "O", "O"], ["O", "X", "X"]]))

    def test_t3_lookahead(self):
        cases = [
            # X has no immediate win; only (1, 0) forces a win.
            ("X creates a fork", [["X", "O", None], [None, None, "X"], [None, None, "O"]],
             {(1, 0)}),
            # X has no immediate win to block; O must play an edge to draw.
            ("O avoids a fork", [["X", None, None], [None, "O", None], [None, None, "X"]],
             {(0, 1), (1, 0), (1, 2), (2, 1)}),
        ]
        for scenario, board, optimal in cases:
            with self.subTest(scenario=scenario):
                self.assertIn(game.minimax(board), optimal)


if __name__ == "__main__":
    unittest.main()
