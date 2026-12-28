from functools import lru_cache

from langchain_core.runnables import Runnable, RunnableLambda

from email_assistant.models.llm import get_llm
from email_assistant.models.schemas import EmailAnalysis, ReplyDraft

from email_assistant.data.guidelines import REPLY_GUIDELINES
from email_assistant.prompts.reply_prompt import reply_prompt

from email_assistant.guardrails.token_guardrails import (
    validate_prompt_tokens,
    process_structured_response
)

from email_assistant.workflows.retry import invoke_with_retry


@lru_cache(maxsize=1)
def get_reply_chain() -> Runnable:

    llm = get_llm()

    structured_llm = llm.with_structured_output(
        ReplyDraft,
        include_raw=True
    )

    token_guardrail = RunnableLambda(
        lambda prompt: validate_prompt_tokens(
            prompt=prompt,
            llm=llm,
            schema=ReplyDraft
        )
    )

    response_processor = RunnableLambda(
        process_structured_response
    )

    chain = (
        reply_prompt
        | token_guardrail
        | structured_llm
        | response_processor
    )

    return chain


def generate_reply(
    email: dict,
    analysis: EmailAnalysis
) -> ReplyDraft:

    chain = get_reply_chain()

    input_data = {
        **email,
        "analysis": analysis.model_dump_json(),
        "guidelines": REPLY_GUIDELINES
    }

    result = invoke_with_retry(
        chain=chain,
        input_data=input_data,
        schema=ReplyDraft,
        operation="Reply generation"
    )

    # Enforce mandatory human review.
    if (
        analysis.urgency == "high"
        or analysis.category in ("refund", "billing")
    ):

        result = result.model_copy(
            update={"needs_human_review": True}
        )

    return result
