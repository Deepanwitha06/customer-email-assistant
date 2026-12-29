
import json
import logging

from pydantic import BaseModel

from email_assistant.config import get_settings

from email_assistant.exceptions.custom_exceptions import (
    TokenLimitError,
    TokenCountingError,
    StructuredOutputError
)

settings = get_settings()
logger = logging.getLogger(__name__)


def validate_prompt_tokens(
    prompt,
    llm,
    schema: type[BaseModel]
):
    """
    Count prompt and schema tokens before sending
    the request to Gemini.
    """

    try:
        # Convert LangChain PromptValue into messages.
        if hasattr(prompt, "to_messages"):
            messages = prompt.to_messages()
        else:
            messages = prompt

        prompt_tokens = llm.get_num_tokens_from_messages(
            messages
        )

        schema_description = json.dumps(
            schema.model_json_schema()
        )

        schema_tokens = llm.get_num_tokens(
            schema_description
        )

        total_tokens = prompt_tokens + schema_tokens

    except Exception as error:
        raise TokenCountingError(
            "Unable to calculate prompt token count."
        ) from error

    logger.info(
        "Prompt tokens: %s, schema tokens: %s, total: %s",
        prompt_tokens,
        schema_tokens,
        total_tokens
    )

    if total_tokens > settings.max_input_tokens:
        raise TokenLimitError(
            f"Prompt token count ({total_tokens}) exceeds "
            f"the configured limit ({settings.max_input_tokens})."
        )

    return prompt


def process_structured_response(response: dict):
    """
    Extract the structured response and record token usage.
    """

    if not isinstance(response, dict):
        raise StructuredOutputError(
            "Expected a structured response dictionary."
        )

    raw_response = response.get("raw")
    parsed_response = response.get("parsed")
    parsing_error = response.get("parsing_error")

    if parsing_error is not None:
        raise parsing_error

    if parsed_response is None:
        raise StructuredOutputError(
            "Gemini did not return a valid structured response."
        )

    if raw_response is not None:
        usage_metadata = getattr(
            raw_response,
            "usage_metadata",
            None
        )

        if usage_metadata:
            logger.info(
                "LLM token usage: %s",
                usage_metadata
            )

    return parsed_response
