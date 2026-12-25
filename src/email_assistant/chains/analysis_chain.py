from email_assistant.config import llm
from email_assistant.schemas import EmailAnalysis
from email_assistant.prompts.analysis_prompt import analysis_prompt
from email_assistant.chains.validation import invoke_with_retry


structured_llm = llm.with_structured_output(EmailAnalysis)

analysis_chain = analysis_prompt | structured_llm


def analyze_email(email: dict) -> EmailAnalysis:
    """Analyze a customer email with validation retry."""

    payload = {
        **email,
        "validation_error": ""
    }

    return invoke_with_retry(analysis_chain, payload)
