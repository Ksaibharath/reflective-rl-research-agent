"""
Evidence retrieval module.

Retrieves supporting evidence for claims
using web search.
"""

from tools.search import search_web


def retrieve_evidence(claim: str) -> str:
    """
    Retrieve supporting evidence for a claim.

    Args:
        claim (str): Factual claim text.

    Returns:
        str: Search results used as evidence.
    """
    return search_web(claim, max_results=3)
