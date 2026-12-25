
from email_assistant.config import llm
from email_assistant.schemas import EmailAnalysis, ReplyDraft
from email_assistant.data import REPLY_GUIDELINES
from email_assistant.prompts.reply_prompt import reply_prompt
from email_assistant.chains.validation import invoke_with_retry


structured_llm = llm.with_structured_output(ReplyDraft)

reply_chain = reply_prompt | structured_llm


def generate_reply(
    email: dict,
    analysis: EmailAnalysis
) -> ReplyDraft:
    """Generate a reply with validation retry."""

    payload = {
        "sender_name": email["sender_name"],
        "subject": email["subject"],
        "body": email["body"],
        "analysis": analysis.model_dump_json(indent=2),
        "guidelines": REPLY_GUIDELINES,
        "validation_error": ""
    }

    return invoke_with_retry(reply_chain, payload)
