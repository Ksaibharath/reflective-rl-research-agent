"""
Evaluation framework for comparing:
RL tool selection vs Rule-Based planner
using hallucination rate.
"""

import json
import os

from agent.planner import create_plan
from agent.executor import run_search
from agent.generator import generate_answer
from verification.claim_extractor import extract_claims
from verification.evidence_retriever import retrieve_evidence
from verification.hallucination_scorer import score_claim

from rl.q_learning import QLearningAgent
from rl.environment import ResearchEnv


def load_benchmark():
    """Load benchmark queries from JSON file."""
    benchmark_path = os.path.join(
        os.path.dirname(__file__),
        "benchmark_tasks.json",
    )

    with open(benchmark_path, "r", encoding="utf-8") as file:
        return json.load(file)


def compute_hallucination_rate(query, use_rl=False, agent=None, env=None):
    """
    Run full pipeline and compute hallucination rate.

    Args:
        use_rl (bool): Whether to use RL policy.
    """

    plan = create_plan(query)

    # Decide action
    if use_rl:
        state = env.get_state(query)
        action = agent.choose_action(state)
    else:
        action = 1 if plan.get("needs_search") else 0

    # Execute action
    if action == 1:
        context = run_search(plan.get("subquestions", []))
    else:
        context = None

    answer = generate_answer(query, context)

    claims = extract_claims(answer)

    verification_results = []

    for claim in claims:
        evidence = retrieve_evidence(claim)
        result = score_claim(claim, evidence)
        verification_results.append(result)

    total_claims = len(verification_results)
    unsupported = sum(
        1 for v in verification_results if v["score"] < 0.5
    )

    hallucination_rate = (
        unsupported / total_claims if total_claims > 0 else 0
    )

    return hallucination_rate


def evaluate_rl_vs_rule():
    """Compare RL vs Rule-Based hallucination rate."""

    queries = load_benchmark()

    env = ResearchEnv()
    agent = QLearningAgent(actions=[0, 1])
    agent.load()

    total_rule = 0
    total_rl = 0

    for query in queries:
        print(f"\nEvaluating: {query}")

        rule_rate = compute_hallucination_rate(query, use_rl=False)
        rl_rate = compute_hallucination_rate(
            query, use_rl=True, agent=agent, env=env
        )

        print(f"Rule-Based Hallucination: {rule_rate:.2f}")
        print(f"RL Hallucination: {rl_rate:.2f}")

        total_rule += rule_rate
        total_rl += rl_rate

    n = len(queries)

    avg_rule = total_rule / n
    avg_rl = total_rl / n

    print("\n========== FINAL COMPARISON ==========")
    print(f"Total Queries: {n}")
    print(f"Rule-Based Avg Hallucination: {avg_rule:.2f}")
    print(f"RL Avg Hallucination: {avg_rl:.2f}")
    print(f"Improvement: {avg_rule - avg_rl:.2f}")


if __name__ == "__main__":
    evaluate_rl_vs_rule()
    