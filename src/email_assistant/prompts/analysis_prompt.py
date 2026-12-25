
from langchain_core.prompts import ChatPromptTemplate

analysis_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
        You are an AI assistant responsible for analyzing
        customer support emails.

        Analyze the provided email and extract:

        1. Category:
           billing, technical, refund,
           feature_request, general

        2. Sentiment:
           positive, neutral, negative

        3. Urgency:
           low, medium, high

        4. A one-sentence summary.

        5. Important key details such as order numbers,
           product names, and reported issues.

        Rules:
        - Use only information present in the email.
        - Do not invent missing information.
        - Choose the most appropriate category.
        - Return structured output matching the schema.
        """
    ),
    (
        "human",
        """
        Sender: {sender_name}

        Subject: {subject}

        Email Body:
        {body}

        Validation feedback from the previous attempt:
        {validation_error}

        If this field is empty, this is the first attempt.
        If it contains an error, correct your previous response.
        """
    )
])
