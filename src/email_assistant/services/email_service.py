from email_assistant.models.schemas import (
    EmailInput,
    EmailResponse
)

from email_assistant.guardrails.input_guardrails import (
    validate_email_input
)

from email_assistant.guardrails.output_guardrails import (
    validate_generated_reply
)

from email_assistant.workflows.analysis_chain import analyze_email
from email_assistant.workflows.reply_chain import generate_reply


def process_email(email: EmailInput) -> EmailResponse:
    """
    Analyze a customer email and generate a validated reply.
    """

    # Step 1: Validate customer input.
    email = validate_email_input(email)

    email_data = email.model_dump()

    # Step 2: Analyze customer email.
    analysis = analyze_email(email_data)

    # Step 3: Generate reply.
    reply = generate_reply(email_data, analysis)

    # Step 4: Validate generated reply.
    reply = validate_generated_reply(reply)

    # Step 5: Return final response.
    return EmailResponse(
        analysis=analysis,
        reply=reply
    )
