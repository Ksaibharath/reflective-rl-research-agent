"""
Fast RL Environment for tool selection.

Lightweight reward design for laptop-friendly training.
"""

from agent.planner import create_plan
from agent.executor import run_search
from agent.generator import generate_answer


class ResearchEnv:
    """
    Lightweight RL environment.

    State:
        - Query length
        - Number of subquestions
        - Planner search flag

    Actions:
        0 → Answer directly
        1 → Search then answer
    """

    def get_state(self, query):
        """Generate simplified state representation."""
        plan = create_plan(query)
        subq = plan.get("subquestions", [])
        needs_search = plan.get("needs_search", False)

        return [
            len(query),
            len(subq),
            int(needs_search),
        ]

    def step(self, query, action):
        """
        Execute action and compute improved lightweight reward.
        """

        plan = create_plan(query)
        planner_suggests_search = plan.get("needs_search", False)

        if action == 1:
            # SEARCH_THEN_ANSWER
            context = run_search(plan.get("subquestions", []))
            answer = generate_answer(query, context)
        else:
            # ANSWER_DIRECT
            answer = generate_answer(query, None)

        reward = 0

        # ✅ Strong planner alignment reward
        if planner_suggests_search and action == 1:
            reward += 4
        elif not planner_suggests_search and action == 0:
            reward += 4
        else:
            reward -= 3

        # ✅ Search cost penalty (small)
        if action == 1:
            reward -= 0.5

        # ✅ Penalize very short lazy answers
        if len(answer) < 200:
            reward -= 1

        next_state = self.get_state(query)

        return next_state, reward
    