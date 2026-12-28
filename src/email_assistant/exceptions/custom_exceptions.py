class EmailAssistantError(Exception):
    """Base exception for the email assistant."""


class StructuredOutputError(EmailAssistantError):
    """The AI returned missing or invalid structured output."""


class RetryExhaustedError(EmailAssistantError):
    """The AI failed to produce valid output after retrying."""


class InputGuardrailError(EmailAssistantError):
    """Customer input violated guardrail rules."""


class OutputGuardrailError(EmailAssistantError):
    """Generated output violated guardrail rules."""


class TokenLimitError(InputGuardrailError):
    """The prompt exceeded the configured token budget."""


class TokenCountingError(EmailAssistantError):
    """The application could not determine the token count."""
