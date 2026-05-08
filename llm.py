"""
LLM utility module.

Handles communication with local Ollama server.
"""

import requests


OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "llama3.2:3b"  # Change if needed


def call_ollama(prompt: str, temperature: float = 0.2) -> str:
    """
    Send prompt to Ollama and return generated response.

    Args:
        prompt (str): Input prompt for the model.
        temperature (float): Sampling temperature.

    Returns:
        str: Model-generated response text.

    Raises:
        RuntimeError: If request fails or server returns error.
    """
    payload = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False,
        "options": {
            "temperature": temperature,
            "num_predict": 800,
        },
    }

    try:
        response = requests.post(
            OLLAMA_URL,
            json=payload,
            timeout=60,  # ✅ Prevent hanging forever
        )

        response.raise_for_status()

    except requests.exceptions.RequestException as exc:
        raise RuntimeError(
            f"Ollama request failed: {exc}"
        ) from exc

    try:
        return response.json()["response"]
    except (KeyError, ValueError) as exc:
        raise RuntimeError(
            "Invalid response format from Ollama."
        ) from exc
        