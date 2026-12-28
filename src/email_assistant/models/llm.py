from functools import lru_cache

from langchain_google_genai import ChatGoogleGenerativeAI

from email_assistant.config import get_settings


@lru_cache(maxsize=1)
def get_llm() -> ChatGoogleGenerativeAI:
    """Create and cache the Gemini LLM instance."""

    settings = get_settings()

    return ChatGoogleGenerativeAI(
        model=settings.model_name,
        google_api_key=settings.google_api_key.get_secret_value(),
        temperature=settings.temperature,
        max_output_tokens=settings.max_output_tokens
    )
