from email_assistant.workflows.retry import invoke_with_retry
from email_assistant.models.schemas import EmailAnalysis


class RetrySuccessChain:

    def __init__(self):
        self.call_count = 0
        self.received_feedback = ""

    def invoke(self, payload):
        self.call_count += 1

        if self.call_count == 1:
            # First attempt: invalid sentiment
            return {
                "category": "billing",
                "sentiment": "angry",
                "urgency": "high",
                "summary": "Duplicate charge reported.",
                "key_details": ["Order 4821"]
            }

        # Second attempt: check validation feedback
        self.received_feedback = payload["validation_error"]

        return {
            "category": "billing",
            "sentiment": "negative",
            "urgency": "high",
            "summary": "Customer reports a duplicate charge.",
            "key_details": ["Order 4821", "Duplicate charge"]
        }


fake_chain = RetrySuccessChain()

payload = {
    "sender_name": "Anita",
    "subject": "Charged twice",
    "body": "I was charged twice for order 4821.",
    "validation_error": ""
}


result = invoke_with_retry(
    chain=fake_chain,
    input_data=payload,
    schema=EmailAnalysis,
    operation="Email analysis"
)


print("\nSuccessful Retry Result:")
print(result.model_dump_json(indent=4))

print("\nTotal calls:", fake_chain.call_count)
print("Validation feedback received:", bool(fake_chain.received_feedback))

assert result.sentiment == "negative"
assert fake_chain.call_count == 2
assert fake_chain.received_feedback != ""

print("\nRetry success test passed!")
