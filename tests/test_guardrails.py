from email_assistant.models.schemas import EmailInput, ReplyDraft
from email_assistant.guardrails.input_guardrails import validate_email_input
from email_assistant.guardrails.output_guardrails import validate_generated_reply
from email_assistant.exceptions.custom_exceptions import (
    InputGuardrailError,
    OutputGuardrailError
)


# Test valid input
email = EmailInput(
    sender_name="Anita",
    subject="Duplicate charge",
    body="I was charged twice for order 4821."
)

assert validate_email_input(email) == email
print("Valid input test passed")


# Test invalid input
try:
    invalid_email = EmailInput(
        sender_name="   ",
        subject="Duplicate charge",
        body="I was charged twice."
    )
    validate_email_input(invalid_email)
except InputGuardrailError:
    print("Invalid input test passed")


# Test valid reply
reply = ReplyDraft(
    subject="Regarding your order",
    body="Could you please share the transaction details?",
    needs_human_review=True
)

assert validate_generated_reply(reply) == reply
print("Valid output test passed")


# Test unsupported claim
try:
    invalid_reply = ReplyDraft(
        subject="Refund update",
        body="Your refund has been processed.",
        needs_human_review=False
    )
    validate_generated_reply(invalid_reply)
except OutputGuardrailError:
    print("Invalid output test passed")