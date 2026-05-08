"""
Hallucination scoring module.

Evaluates whether extracted claims are supported
by retrieved evidence using LLM-based verification.
"""

import json
from utils.llm import call_ollama


SCORING_PROMPT = """
You are a strict factual verification system.

Your job is to verify whether a claim is supported by the provided evidence.

Be conservative:
- If evidence is weak → mark Partially Supported.
- If evidence does not clearly confirm the claim → mark Not Supported.
- Do NOT assume correctness.

Return ONLY valid JSON:

{{
  "label": "Supported / Partially Supported / Not Supported",
  "score": number_between_0_and_1
}}

Scoring rules:
1.0 = directly and clearly supported
0.5 = partially or indirectly supported
0.0 = not supported or contradicted

Claim:
{claim}

Evidence:
{evidence}
"""


def score_claim(claim: str, evidence: str) -> dict:
    """
    Score a claim based on supporting evidence.

    Args:
        claim (str): Extracted factual claim.
        evidence (str): Retrieved supporting evidence text.

    Returns:
        dict: {
            "label": str,
            "score": float
        }
    """
    prompt = SCORING_PROMPT.format(
        claim=claim,
        evidence=evidence,
    )

    response = call_ollama(prompt, temperature=0)

    try:
        json_start = response.find("{")
        json_end = response.rfind("}") + 1
        json_str = response[json_start:json_end]
        result = json.loads(json_str)

        return {
            "label": result.get("label", "Unknown"),
            "score": float(result.get("score", 0.0)),
        }

    except (json.JSONDecodeError, ValueError, TypeError):
        # If model returns malformed JSON
        return {
            "label": "Unknown",
            "score": 0.0,
        }
        