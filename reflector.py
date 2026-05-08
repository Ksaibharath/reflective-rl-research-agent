"""
Reflection module.

Improves generated answers by correcting
unsupported or weak claims.
"""

from utils.llm import call_ollama


REFLECTION_PROMPT = """
You are a critical research reviewer.

The original answer may contain unsupported claims.

Verification Results:
{verification_results}

Original Answer:
{original_answer}

Tasks:
1. Remove or correct unsupported claims.
2. Improve factual accuracy.
3. Maintain structure.
4. Do not invent new unsupported facts.

Provide the revised answer only.
"""


def reflect_answer(original_answer: str, verification_results: list) -> str:
    """
    Revise answer based on claim verification.

    Args:
        original_answer (str): Initial generated answer.
        verification_results (list): Claim scoring results.

    Returns:
        str: Revised answer text.
    """
    formatted_results = "\n".join(
        [
            f"Claim: {v['claim']} | "
            f"Label: {v['label']} | "
            f"Score: {v['score']}"
            for v in verification_results
        ]
    )

    prompt = REFLECTION_PROMPT.format(
        verification_results=formatted_results,
        original_answer=original_answer,
    )

    return call_ollama(prompt, temperature=0.2)
