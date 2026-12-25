from fastapi import FastAPI, HTTPException

from email_assistant.schemas import EmailInput, EmailResponse
from email_assistant.chains.email_chain import process_email


app = FastAPI(
    title="AI Customer Email Assistant",
    description="Analyze customer emails and generate professional replies.",
    version="1.0.0"
)


@app.get("/health")
def health_check():
    return {"status": "healthy"}


@app.post(
    "/api/v1/emails/process",
    response_model=EmailResponse
)
def process_customer_email(email: EmailInput):
    try:
        return process_email(email)

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail="Unable to process the customer email."
        ) from error