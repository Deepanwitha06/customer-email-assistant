from functools import lru_cache

from langchain_core.runnables import Runnable, RunnableLambda

from email_assistant.models.llm import get_llm
from email_assistant.models.schemas import EmailAnalysis
from email_assistant.prompts.analysis_prompt import analysis_prompt

from email_assistant.guardrails.token_guardrails import (
    validate_prompt_tokens,
    process_structured_response
)

from email_assistant.workflows.retry import invoke_with_retry


@lru_cache(maxsize=1)
def get_analysis_chain() -> Runnable:

    llm = get_llm()

    structured_llm = llm.with_structured_output(
        EmailAnalysis,
        include_raw=True
    )

    token_guardrail = RunnableLambda(
        lambda prompt: validate_prompt_tokens(
            prompt=prompt,
            llm=llm,
            schema=EmailAnalysis
        )
    )

    response_processor = RunnableLambda(
        process_structured_response
    )

    chain = (
        analysis_prompt
        | token_guardrail
        | structured_llm
        | response_processor
    )

    return chain


def analyze_email(email: dict) -> EmailAnalysis:

    chain = get_analysis_chain()

    return invoke_with_retry(
        chain=chain,
        input_data=email,
        schema=EmailAnalysis,
        operation="Email analysis"
    )
