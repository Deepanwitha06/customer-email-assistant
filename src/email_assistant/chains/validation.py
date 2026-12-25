from pydantic import ValidationError
from langchain_core.exceptions import OutputParserException


def invoke_with_retry(chain, payload: dict):
    """ Invoke a chain and retry once if output validation fails. """

    for attempt in range(2):
        try:
            return chain.invoke(payload)

        except (ValidationError, OutputParserException) as error:
            if attempt == 1:
                raise ValueError("LLM response failed validation after retry.") from error

            # Pass the validation error to the next LLM call
            payload["validation_error"] = str(error)

    raise ValueError("Unable to generate a valid response.")
