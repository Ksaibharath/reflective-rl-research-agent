"""
Confidence scoring module.

Computes overall confidence score for generated answers
based on verification summary.
"""

import json
from utils.llm import call_ollama


CONFIDENCE_PROMPT = """
You are an evaluation assistant.

Given the final revised answer and verification summary,
assign an overall confidence score between 0 and 1.

Return ONLY JSON:

{{
  "confidence": number_between_0_and_1
}}

Revised Answer:
{answer}

Verification Summary:
{verification}
"""


def compute_confidence(answer: str, verification_summary: str) -> float:
    """
    Compute confidence score for an answer.

    Args:
        answer (str): Final answer text.
        verification_summary (str): Claim verification results.

    Returns:
        float: Confidence score between 0 and 1.
    """
    prompt = CONFIDENCE_PROMPT.format(
        answer=answer,
        verification=verification_summary
    )

    response = call_ollama(prompt, temperature=0)

    try:
        json_start = response.find("{")
        json_end = response.rfind("}") + 1
        json_str = response[json_start:json_end]
        result = json.loads(json_str)
        return float(result.get("confidence", 0.5))

    except (json.JSONDecodeError, ValueError, TypeError):
        # Safe fallback if model returns invalid JSON
        return 0.5
    