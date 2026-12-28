
from email_assistant.workflows.retry import invoke_with_retry
from email_assistant.models.schemas import EmailAnalysis
from email_assistant.exceptions.custom_exceptions import RetryExhaustedError


class AlwaysFailChain:

    def __init__(self):
        self.call_count = 0

    def invoke(self, payload):
        self.call_count += 1

        # Return invalid sentiment on every attempt
        return {
            "category": "billing",
            "sentiment": "angry",
            "urgency": "high",
            "summary": "Duplicate charge reported.",
            "key_details": ["Order 4821"],
        }


fake_chain = AlwaysFailChain()

payload = {
    "validation_error": ""
}

try:
    invoke_with_retry(
        chain=fake_chain,
        input_data=payload,
        schema=EmailAnalysis,
        operation="Email analysis",
    )

    raise AssertionError(
        "Expected RetryExhaustedError, but no exception was raised."
    )

except RetryExhaustedError as error:
    print("Retry exhausted:", error)


print("Total calls:", fake_chain.call_count)

assert fake_chain.call_count == 2

print("Retry failure test passed!")
