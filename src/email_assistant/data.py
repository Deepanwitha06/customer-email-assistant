SAMPLE_EMAILS = [
    {
        "sender_name": "Anita",
        "subject": "Charged twice for my order",
        "body": (
            "I was charged twice for order 4821. "
            "Please fix this today, I need the money back."
        )
    },
    {
        "sender_name": "Rahul",
        "subject": "Love the new dashboard",
        "body": (
            "The new dashboard is great. "
            "Could you add dark mode?"
        )
    },
    {
        "sender_name": "Priya",
        "subject": "Unable to log in",
        "body": (
            "I am unable to log in to my account. "
            "I keep getting an error message."
        )
    },
    {
        "sender_name": "Arun",
        "subject": "Refund status",
        "body": (
            "I requested a refund for order 7890 last week. "
            "Could you please check its status?"
        )
    },
    {
        "sender_name": "Meera",
        "subject": "Product information",
        "body": (
            "Hello, I would like to know more about "
            "the features available in your premium plan."
        )
    }
]


# Predefined reply guidelines
REPLY_GUIDELINES = """
1. Be polite, concise, and professional.
2. Always address the customer by their name.
3. Never promise refunds or deadlines that are not
   explicitly mentioned in the guidelines.
4. Acknowledge the customer's frustration when
   the sentiment is negative.
5. Ask a clarifying question when important details
   are missing.
6. Use a tone appropriate to the customer's
   sentiment and urgency.
7. Include only facts present in the customer email
   or these guidelines.
8. Recommend human review when necessary.
"""
