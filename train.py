"""
Training script for RL-based tool selection.
"""

from rl.q_learning import QLearningAgent
from rl.environment import ResearchEnv
from evaluation.evaluator import load_benchmark


def train(episodes=3):
    """
    Train Q-learning agent over benchmark queries.
    """
    queries = load_benchmark()
    env = ResearchEnv()

    agent = QLearningAgent(actions=[0, 1])

    for episode in range(episodes):
        print(f"\nEpisode {episode + 1}")

        for query in queries:
            print(f"Processing: {query[:50]}...")

            state = env.get_state(query)
            action = agent.choose_action(state)

            next_state, reward = env.step(query, action)

            agent.update(state, action, reward, next_state)

            print(f"Action: {action} | Reward: {reward:.2f}")

    return agent


if __name__ == "__main__":
    trained_agent = train(episodes=3)
    trained_agent.save()
    print("\nQ-table saved to rl/q_table.json")
    