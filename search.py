"""
Web search tool module.

Uses DuckDuckGo search API to retrieve
web results for research queries.
"""

from ddgs import DDGS


def search_web(query: str, max_results: int = 5) -> str:
    """
    Perform web search for a query.

    Args:
        query (str): Search query.
        max_results (int): Number of results.

    Returns:
        str: Formatted search results text.
    """
    results_text = ""

    with DDGS() as ddgs:
        results = ddgs.text(query, max_results=max_results)

        for result in results:
            results_text += f"Title: {result.get('title', '')}\n"
            results_text += f"Snippet: {result.get('body', '')}\n"
            results_text += f"Link: {result.get('href', '')}\n\n"

    return results_text
