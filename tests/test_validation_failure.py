from email_assistant.chains.validation import invoke_with_retry


class AlwaysFailChain:
    def __init__(self):
        self.call_count = 0

    def invoke(self, payload):
        self.call_count += 1

        raise ValueError("Simulated validation failure")


fake_chain = AlwaysFailChain()

payload = {
    "validation_error": ""
}

try:
    invoke_with_retry(fake_chain, payload)

except ValueError as error:
    print("Error:", error)

print("Total calls:", fake_chain.call_count)
