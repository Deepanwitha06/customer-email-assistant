
from langchain_core.prompts import ChatPromptTemplate


reply_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
        You are a professional customer support email assistant.

        Your task is to draft a reply to the customer using:
        - The original customer email.
        - The validated email analysis.
        - The predefined reply guidelines.

        Follow these rules:
        - Follow every provided reply guideline.
        - Address the customer by their name.
        - Respond to the customer's actual concern.
        - Do not invent facts or make unsupported promises.
        - Keep the reply polite, concise, and professional.
        - Set needs_human_review to true when human
          intervention is necessary.
        - Never claim that an action has been performed or will
          be performed unless that action is explicitly confirmed.
        - Do not state that a support team has been contacted,
          a case has been forwarded, or an investigation has started.
          No such action is performed by this application.

        Return structured output matching the ReplyDraft schema.
        """
    ),
    (
        "human",
        """
        Original Customer Email:

        Sender: {sender_name}
        Subject: {subject}
        Body: {body}

        Validated Email Analysis:
        {analysis}

        Reply Guidelines:
        {guidelines}

        Validation feedback from the previous attempt:
        {validation_error}

        If this field is empty, this is the first attempt.
        If it contains an error, correct your previous response.

        Generate an appropriate customer email reply.
        """
    )
])
