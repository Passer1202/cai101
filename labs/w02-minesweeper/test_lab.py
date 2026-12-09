import unittest
from minesweeper import MinesweeperAI, Sentence


class W02(unittest.TestCase):
    def test_t1_direct(self):
        a, b = (0, 0), (0, 1)
        self.assertEqual(Sentence({a,b}, 0).known_safes(), {a,b})
        self.assertEqual(Sentence({a,b}, 2).known_mines(), {a,b})
        self.assertEqual(Sentence({a,b}, 1).known_safes(), set())
        self.assertEqual(Sentence({a,b}, 1).known_mines(), set())

    def test_t2_updates(self):
        a, b, c = (0, 0), (0, 1), (1, 0)
        sentence = Sentence({a,b,c}, 2)
        sentence.mark_mine(a)
        sentence.mark_mine(a)
        sentence.mark_safe(b)
        self.assertEqual((sentence.cells, sentence.count), ({c}, 1))

    def test_t3_clues(self):
        a, b, c = (0, 1), (1, 0), (1, 1)
        ai = MinesweeperAI(2, 2)
        ai.mark_mine(a)
        ai.mark_safe(b)
        self.assertEqual(ai.remaining_sentence({a,b,c}, 1), ({c}, 0))
        ai.add_knowledge((0,0), 1)
        self.assertIn(c, ai.safes)

    def test_t4_choices(self):
        ai = MinesweeperAI(2, 2, seed=101)
        ai.moves_made = {(0,0)}
        ai.mines = {(0,1)}
        ai.safes = {(0,0),(1,0)}
        self.assertEqual(ai.make_safe_move(), (1,0))
        ai.moves_made.add((1,0))
        self.assertIsNone(ai.make_safe_move())
        self.assertEqual(ai.make_random_move(), (1,1))
        ai.moves_made.add((1,1))
        self.assertIsNone(ai.make_random_move())


if __name__ == "__main__":
    unittest.main()
