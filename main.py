"""
Main entry point for the Reflective Research Agent.

Pipeline:
1. Planning
2. Tool execution
3. Answer generation
4. Claim extraction
5. Verification
6. Reflection (if needed)
7. Confidence scoring
"""

import os

from agent.planner import create_plan
from agent.executor import run_search
from agent.generator import generate_answer
from agent.reflector import reflect_answer
from agent.confidence import compute_confidence
from verification.claim_extractor import extract_claims
from verification.evidence_retriever import retrieve_evidence
from verification.hallucination_scorer import score_claim


def ensure_logs_folder():
    """Ensure logs directory exists."""
    if not os.path.exists("logs"):
        os.makedirs("logs")


def save_log(filename, content):
    """Save content to logs directory."""
    with open(f"logs/{filename}", "w", encoding="utf-8") as file:
        file.write(content)


def main():
    """Run the interactive research agent."""
    ensure_logs_folder()

    query = input("Enter research query:\n> ")

    print("\n[PLANNING...]")
    plan = create_plan(query)
    print("Plan:", plan)

    search_context = None
    if plan.get("needs_search"):
        print("\n[EXECUTING SEARCH...]")
        search_context = run_search(plan.get("subquestions", []))
        save_log("search_results.txt", search_context)

    print("\n[GENERATING INITIAL ANSWER...]")
    answer = generate_answer(query, search_context)
    save_log("initial_answer.txt", answer)

    print("\n[EXTRACTING CLAIMS...]")
    claims = extract_claims(answer)

    verification_results = []

    print("\n[VERIFYING CLAIMS...]")
    for claim in claims:
        evidence = retrieve_evidence(claim)
        result = score_claim(claim, evidence)

        verification_results.append(
            {
                "claim": claim,
                "label": result["label"],
                "score": result["score"],
            }
        )

    total_claims = len(verification_results)
    unsupported = sum(
        1 for v in verification_results if v["score"] < 0.5
    )

    hallucination_rate = (
        unsupported / total_claims if total_claims > 0 else 0
    )

    print("\nVerification Results:")
    for item in verification_results:
        print(item)

    print(f"\nHallucination Rate (Initial): {hallucination_rate:.2f}")

    reflection_triggered = any(
        v["score"] < 0.5 for v in verification_results
    )

    if reflection_triggered:
        print("\n[REFLECTING AND REVISING ANSWER...]")
        revised_answer = reflect_answer(answer, verification_results)
    else:
        revised_answer = answer

    save_log("final_answer.txt", revised_answer)

    confidence = compute_confidence(
        revised_answer,
        str(verification_results),
    )

    print("\n========== FINAL REVISED ANSWER ==========\n")
    print(revised_answer)
    print("\nConfidence Score:", confidence)


if __name__ == "__main__":
    main()
    