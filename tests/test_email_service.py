from email_assistant.models.schemas import EmailInput, EmailResponse
from email_assistant.services.email_service import process_email


email = EmailInput(
    sender_name="Anita",
    subject="Charged twice for my order",
    body=(
        "I was charged twice for order 4821. "
        "Please fix this today, I need the money back."
    )
)


# Process the complete customer email
result = process_email(email)


# Verify the response type
assert isinstance(result, EmailResponse)

# Verify the analysis
assert result.analysis.category == "billing"
assert result.analysis.sentiment == "negative"
assert result.analysis.urgency == "high"

# Verify the generated reply
assert result.reply.subject.strip()
assert result.reply.body.strip()

# Verify mandatory human review
assert result.reply.needs_human_review is True


print("\n========== EMAIL ANALYSIS ==========")
print(result.analysis.model_dump_json(indent=4))

print("\n========== GENERATED REPLY ==========")
print(result.reply.model_dump_json(indent=4))

print("\nComplete email service test passed!")
