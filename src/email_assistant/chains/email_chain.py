from email_assistant.schemas import EmailInput, EmailResponse
from email_assistant.chains.analysis_chain import analyze_email
from email_assistant.chains.reply_chain import generate_reply


def process_email(email: EmailInput) -> EmailResponse:
    """Analyze an email and generate a validated reply."""

    # Step 1: Analyze the email
    analysis = analyze_email(email.model_dump())

    # Step 2: Generate a reply using the analysis
    reply = generate_reply(email.model_dump(), analysis)

    # Step 3: Combine both validated results
    return EmailResponse(
        analysis=analysis,
        reply=reply
    )
