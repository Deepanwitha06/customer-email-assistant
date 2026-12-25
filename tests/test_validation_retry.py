from pydantic import ValidationError

from email_assistant.chains.validation import invoke_with_retry
from email_assistant.schemas import EmailAnalysis


class FakeChain:
    """Simulates an LLM chain for testing retry behavior."""

    def __init__(self):
        self.call_count = 0
        self.received_payloads = []

    def invoke(self, payload):
        self.call_count += 1
        self.received_payloads.append(payload.copy())

        if self.call_count == 1:
            # Simulate invalid LLM output
            EmailAnalysis(
                category="billing",
                sentiment="angry",  # Invalid value
                urgency="high",
                summary="Duplicate charge reported.",
                key_details=["Order 4821"]
            )

        # Return valid output on the second attempt
        return EmailAnalysis(
            category="billing",
            sentiment="negative",
            urgency="high",
            summary="Duplicate charge reported.",
            key_details=["Order 4821"]
        )


fake_chain = FakeChain()

payload = {
    "sender_name": "Anita",
    "subject": "Charged twice",
    "body": "I was charged twice for order 4821.",
    "validation_error": ""
}

result = invoke_with_retry(fake_chain, payload)

print("\nRetry Test Result:")
print(result.model_dump_json(indent=4))

print("\nTotal LLM calls:", fake_chain.call_count)

print(
    "Validation error passed to retry:",
    bool(fake_chain.received_payloads[1]["validation_error"])
)
