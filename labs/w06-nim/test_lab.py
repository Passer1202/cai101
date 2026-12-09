import random
import unittest
from nim_ai import NimAI, available_actions


class W06(unittest.TestCase):
    def test_t1_read(self):
        agent = NimAI()
        action = (0,1)
        self.assertEqual(agent.get_q_value([2,1], action), 0)
        agent.q[((2,1),action)] = -0.5
        self.assertEqual(agent.get_q_value([2,1], action), -0.5)

    def test_t2_update(self):
        agent = NimAI(alpha=0.5)
        agent.q[((2,0),(0,1))] = -0.2
        agent.q[((2,0),(0,2))] = -0.6
        self.assertAlmostEqual(agent.best_future_reward([2,0]), -0.2)
        self.assertEqual(agent.best_future_reward([0,0]), 0)
        agent.update([2,0], (0,2), [0,0], -1)
        self.assertAlmostEqual(agent.get_q_value([2,0], (0,2)), -0.8)

    def test_t3_choices(self):
        agent = NimAI(epsilon=1)
        agent.q[((2,1),(1,1))] = 1
        self.assertEqual(agent.choose_action([2,1], epsilon=False), (1,1))
        original_state = random.getstate()
        try:
            random.seed(101)
            explored = {agent.choose_action([2,1]) for _ in range(30)}
        finally:
            random.setstate(original_state)
        self.assertGreater(len(explored), 1)
        self.assertLessEqual(explored, available_actions([2,1]))
        self.assertIsNone(agent.choose_action([0,0]))


if __name__ == "__main__":
    unittest.main()
