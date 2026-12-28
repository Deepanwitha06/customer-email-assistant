
import logging

from fastapi import FastAPI, HTTPException, status

from email_assistant.models.schemas import EmailInput, EmailResponse
from email_assistant.services.email_service import process_email
from email_assistant.exceptions.custom_exceptions import (
    InputGuardrailError,
    OutputGuardrailError,
    RetryExhaustedError,
    TokenLimitError,
    TokenCountingError,
    StructuredOutputError,
)

logger = logging.getLogger(__name__)

app = FastAPI(
    title="AI Customer Email Assistant",
    description="Analyze customer emails and generate professional replies.",
    version="1.0.0",
)


@app.get("/health")
def health_check():
    return {"status": "healthy"}


@app.post(
    "/api/v1/emails/process",
    response_model=EmailResponse,
    status_code=status.HTTP_200_OK,
)
def process_customer_email(email: EmailInput):
    try:
        return process_email(email)

    except TokenLimitError as error:
        raise HTTPException(
            status_code=status.HTTP_413_REQUEST_ENTITY_TOO_LARGE,
            detail=str(error),
        ) from error

    except InputGuardrailError as error:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(error),
        ) from error

    except (
        RetryExhaustedError,
        StructuredOutputError,
        OutputGuardrailError,
    ) as error:
        logger.exception("Email processing failed")
        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY,
            detail="Unable to generate a valid email response.",
        ) from error

    except TokenCountingError as error:
        logger.exception("Token counting failed")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Unable to validate the prompt token count.",
        ) from error

    except Exception as error:
        logger.exception("Unexpected email processing error")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="An unexpected error occurred while processing the email.",
        ) from error
