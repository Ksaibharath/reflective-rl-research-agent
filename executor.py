"""
Executor module.

Handles tool execution such as web search
for planned sub-questions.
"""

from tools.search import search_web


def run_search(subquestions: list) -> str:
    """
    Execute web search for each sub-question.

    Args:
        subquestions (list): List of search queries.

    Returns:
        str: Combined search results text.
    """
    combined_results = ""

    for question in subquestions:
        print(f"[SEARCHING]: {question}")
        results = search_web(question)

        combined_results += f"\n### Results for: {question}\n"
        combined_results += results

    return combined_results
