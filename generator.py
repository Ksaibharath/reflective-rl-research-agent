"""
Answer generation module.

Generates final research answer using
context from search results.
"""

from utils.llm import call_ollama


GENERATOR_PROMPT = """
You are a professional research assistant.

Using the research context below, generate
a detailed, structured answer.

Research Context:
{context}

User Question:
{query}

Instructions:
- Provide clear sections.
- Use bullet points if helpful.
- Be factual and analytical.
"""


def generate_answer(query: str, context: str | None) -> str:
    """
    Generate final answer from query and context.

    Args:
        query (str): User question.
        context (str | None): Search results.

    Returns:
        str: Generated answer text.
    """
    prompt = GENERATOR_PROMPT.format(
        context=context if context else "No external research used.",
        query=query,
    )

    return call_ollama(prompt)
