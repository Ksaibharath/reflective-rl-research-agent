"""
Claim extraction module.

Extracts atomic factual claims from generated answers
for hallucination verification.
"""

import json
from utils.llm import call_ollama


CLAIM_EXTRACTION_PROMPT = """
You are a factual analysis assistant.

Extract clear, atomic factual claims from the text below.

Rules:
- Each claim must be a standalone factual statement.
- Do not include opinions.
- Keep claims concise.
- Output ONLY valid JSON list format.

Example:
[
  "Claim 1",
  "Claim 2"
]

Text:
"""


def extract_claims(answer: str) -> list:
    """
    Extract atomic factual claims from answer text.

    Args:
        answer (str): Generated answer text.

    Returns:
        list: List of extracted claim strings.
    """
    prompt = CLAIM_EXTRACTION_PROMPT + answer

    response = call_ollama(prompt, temperature=0)

    try:
        json_start = response.find("[")
        json_end = response.rfind("]") + 1
        json_str = response[json_start:json_end]
        claims = json.loads(json_str)
        return claims

    except (json.JSONDecodeError, ValueError):
        # If model output is malformed, return empty list
        return []
    