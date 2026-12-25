
from email_assistant.schemas import EmailInput
from email_assistant.chains.email_chain import process_email

email = EmailInput(
    sender_name="Anita",
    subject="Charged twice for my order",
    body=(
        "I was charged twice for order 4821. "
        "Please fix this today, I need the money back."
    )
)

result = process_email(email)

print("\nComplete Email Processing Result:")
print(result.model_dump_json(indent=4))
