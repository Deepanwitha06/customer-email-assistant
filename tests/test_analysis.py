from email_assistant.workflows.analysis_chain import analyze_email


email = {
    "sender_name": "Anita",
    "subject": "Charged twice for my order",
    "body": (
        "I was charged twice for order 4821. "
        "Please fix this today, I need the money back."
    )
}


result = analyze_email(email)


print("\nEmail Analysis:")
print(result.model_dump_json(indent=4))
