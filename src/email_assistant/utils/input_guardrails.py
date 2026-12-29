from email_assistant.exceptions.custom_exceptions import (
    InputGuardrailError
)

from email_assistant.models.schemas import EmailInput


def validate_email_input(email: EmailInput) -> EmailInput:
    """
    Validate customer email input before processing.
    """

    # Reject whitespace-only values.
    if not email.sender_name.strip():
        raise InputGuardrailError(
            "Customer name cannot be empty."
        )

    if not email.subject.strip():
        raise InputGuardrailError(
            "Email subject cannot be empty."
        )

    if not email.body.strip():
        raise InputGuardrailError(
            "Email body cannot be empty."
        )

    # Prevent excessively large email content.
    max_body_length = 10000

    if len(email.body) > max_body_length:
        raise InputGuardrailError(
            f"Email body exceeds the maximum "
            f"length of {max_body_length} characters."
        )

    return email
