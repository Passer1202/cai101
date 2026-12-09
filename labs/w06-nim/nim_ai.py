"""Student strategy with the CS50 NimAI interface."""


def available_actions(state):
    return {(pile, amount) for pile, count in enumerate(state) for amount in range(1, count + 1)}


class NimAI:
    def __init__(self, alpha=0.5, epsilon=0.1):
        self.q = {}
        self.alpha = alpha
        self.epsilon = epsilon

    def update(self, old_state, action, new_state, reward):
        old_q = self.get_q_value(old_state, action)
        future = self.best_future_reward(new_state)
        self.update_q_value(old_state, action, old_q, reward, future)

    def get_q_value(self, state, action):
        """Return learned value for (state, action); unseen pairs have value zero."""
        raise NotImplementedError("W06-T1: read the Q table")

    def update_q_value(self, state, action, old_q, reward, future_rewards):
        """Store the interpolated estimate at (tuple(state), action)."""
        raise NotImplementedError("W06-T2: update from reward and best future value")

    def best_future_reward(self, state):
        """Return largest Q among legal actions, or zero at terminal."""
        raise NotImplementedError("W06-T2: estimate remaining reward")

    def choose_action(self, state, epsilon=True):
        """Choose a legal action using epsilon-greedy, or None at terminal."""
        raise NotImplementedError("W06-T3: implement exploitation and exploration")
