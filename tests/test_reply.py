from email_assistant.chains.analysis_chain import analyze_email
from email_assistant.chains.reply_chain import generate_reply


email = {
    "sender_name": "Anita",
    "subject": "Charged twice for my order",
    "body": (
        "I was charged twice for order 4821. "
        "Please fix this today, I need the money back."
    )
}

# First chain: Analyze the email
analysis = analyze_email(email)

# Second chain: Generate the reply using the analysis
reply = generate_reply(email, analysis)

print("\nGenerated Customer Reply:")
print(reply.model_dump_json(indent=4))
