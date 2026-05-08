"""
Simple tabular Q-learning implementation
for discrete action selection.
"""

import random
import json


class QLearningAgent:
    """
    Q-learning agent for discrete action space.

    Args:
        actions (list): List of possible actions.
        alpha (float): Learning rate.
        gamma (float): Discount factor.
        epsilon (float): Exploration probability.
    """

    def __init__(self, actions, alpha=0.1, gamma=0.9, epsilon=0.2):
        self.q_table = {}
        self.actions = actions
        self.alpha = alpha
        self.gamma = gamma
        self.epsilon = epsilon

    def get_state_key(self, state):
        """Convert state list to tuple key."""
        return tuple(state)

    def choose_action(self, state):
        """Select action using epsilon-greedy strategy."""
        state_key = self.get_state_key(state)

        if random.random() < self.epsilon:
            return random.choice(self.actions)

        if state_key not in self.q_table:
            self.q_table[state_key] = [0] * len(self.actions)

        return self.actions[
            self.q_table[state_key].index(
                max(self.q_table[state_key])
            )
        ]

    def update(self, state, action, reward, next_state):
        """Update Q-table using Bellman equation."""
        state_key = self.get_state_key(state)
        next_key = self.get_state_key(next_state)

        if state_key not in self.q_table:
            self.q_table[state_key] = [0] * len(self.actions)

        if next_key not in self.q_table:
            self.q_table[next_key] = [0] * len(self.actions)

        action_index = self.actions.index(action)
        best_next = max(self.q_table[next_key])

        self.q_table[state_key][action_index] += self.alpha * (
            reward
            + self.gamma * best_next
            - self.q_table[state_key][action_index]
        )

    def save(self, path="rl/q_table.json"):
        """Save Q-table to file."""
        with open(path, "w", encoding="utf-8") as f:
            json.dump(
                {str(k): v for k, v in self.q_table.items()},
                f,
                indent=2,
            )

    def load(self, path="rl/q_table.json"):
        """Load Q-table from file."""
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)

        self.q_table = {
            tuple(map(int, k.strip("()").split(","))): v
            for k, v in data.items()
        }
        