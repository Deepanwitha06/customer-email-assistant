
from pydantic import ValidationError

from email_assistant.chains.validation import invoke_with_retry
from email_assistant.schemas import EmailAnalysis


class AlwaysFailChain:
    def __init__(self):
        self.call_count = 0

    def invoke(self, payload):
        self.call_count += 1

        # Invalid sentiment on every attempt
        return EmailAnalysis(
            category="billing",
            sentiment="angry",
            urgency="high",
            summary="Duplicate charge reported.",
            key_details=["Order 4821"]
        )


fake_chain = AlwaysFailChain()

payload = {
    "validation_error": ""
}

try:
    invoke_with_retry(fake_chain, payload)

except ValueError as error:
    print("Error:", error)

print("Total calls:", fake_chain.call_count)
