from email_assistant.exceptions.custom_exceptions import (
    OutputGuardrailError
)

from email_assistant.models.schemas import ReplyDraft


def validate_generated_reply(
    reply: ReplyDraft
) -> ReplyDraft:
    """
    Validate the generated reply against application rules.
    """

    if not reply.subject.strip():
        raise OutputGuardrailError(
            "Generated reply subject cannot be empty."
        )

    if not reply.body.strip():
        raise OutputGuardrailError(
            "Generated reply body cannot be empty."
        )

    # These actions are not performed by our application.
    prohibited_phrases = [
        "refund has been processed",
        "refund has been issued",
        "support team has been contacted",
        "case has been forwarded",
        "investigation has started"
    ]

    reply_text = reply.body.lower()

    for phrase in prohibited_phrases:

        if phrase in reply_text:
            raise OutputGuardrailError(
                f"Generated reply contains an unsupported "
                f"claim: '{phrase}'."
            )

    return reply
