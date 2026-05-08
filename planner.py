"""
Planner module.

Breaks user query into sub-questions and determines
whether web search is required.
"""

import json
from utils.llm import call_ollama


PLANNER_PROMPT = """
You are a research planning assistant.

Given a user query:
1. Break it into clear sub-questions.
2. Decide whether web search is needed.
3. Respond ONLY in valid JSON format:

{
  "needs_search": true/false,
  "subquestions": ["question1", "question2"]
}

User Query:
"""


def create_plan(query: str) -> dict:
    """
    Create research plan for a query.

    Args:
        query (str): User research question.

    Returns:
        dict: {
            "needs_search": bool,
            "subquestions": list
        }
    """
    prompt = PLANNER_PROMPT + query
    response = call_ollama(prompt, temperature=0)

    try:
        json_start = response.find("{")
        json_end = response.rfind("}") + 1
        json_str = response[json_start:json_end]
        return json.loads(json_str)

    except (json.JSONDecodeError, ValueError):
        return {
            "needs_search": True,
            "subquestions": [query],
        }
        