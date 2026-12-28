# AI Customer Email Assistant

An AI-powered customer support email assistant built using **Python, LangChain, Google Gemini, Pydantic, and FastAPI**.

The application analyzes incoming customer emails, identifies their category, sentiment, and urgency, extracts important details, and generates professional reply drafts.

## Features

- Customer email classification.
- Sentiment and urgency detection.
- Email summary and key detail extraction.
- AI-generated customer reply drafts.
- Structured output validation using Pydantic.
- Automatic retry when LLM output validation fails.
- Input and output guardrails.
- Prompt token limit validation.
- CLI interface for processing sample or custom emails.
- FastAPI endpoints for email processing and health checks.
- Human review flag for cases requiring intervention.

## Tech Stack

- Python 3.12
- LangChain
- Google Gemini
- Pydantic
- Pydantic Settings
- FastAPI
- Uvicorn
- python-dotenv

## Project Structure

```text
customer-email-assistant/
│
├── src/
│   └── email_assistant/
│       ├── __init__.py
│       ├── config.py
│       │
│       ├── api/
│       │   ├── __init__.py
│       │   └── main.py
│       │
│       ├── cli/
│       │   ├── __init__.py
│       │   ├── __main__.py
│       │   └── main.py
│       │
│       ├── data/
│       │   ├── __init__.py
│       │   ├── guidelines.py
│       │   └── sample_emails.py
│       │
│       ├── exceptions/
│       │   ├── __init__.py
│       │   └── custom_exceptions.py
│       │
│       ├── guardrails/
│       │   ├── __init__.py
│       │   ├── input_guardrails.py
│       │   ├── output_guardrails.py
│       │   └── token_guardrails.py
│       │
│       ├── models/
│       │   ├── __init__.py
│       │   ├── llm.py
│       │   └── schemas.py
│       │
│       ├── prompts/
│       │   ├── __init__.py
│       │   ├── analysis_prompt.py
│       │   └── reply_prompt.py
│       │
│       ├── services/
│       │   ├── __init__.py
│       │   └── email_service.py
│       │
│       └── workflows/
│           ├── __init__.py
│           ├── analysis_chain.py
│           ├── reply_chain.py
│           └── retry.py
│
├── tests/
├── .env
├── .env.example
├── .gitignore
├── pyproject.toml
├── requirements.txt
└── README.md
```

## Setup Instructions

### 1. Clone the repository

```powershell
git clone [YOUR_GITHUB_REPOSITORY_URL]
cd customer-email-assistant
```

### 2. Create a virtual environment

```powershell
py -m venv .venv
```

### 3. Activate the virtual environment

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```powershell
py -m pip install -r requirements.txt
```

### 5. Configure environment variables

Create a `.env` file in the project root using `.env.example` as a reference.

```env
GOOGLE_API_KEY=your_google_api_key
MODEL_NAME=gemini-3.5-flash-lite
TEMPERATURE=0.2
MAX_INPUT_TOKENS=30000
MAX_OUTPUT_TOKENS=2000
```

Replace `your_google_api_key` with your actual Google Gemini API key.

**Important:** Never commit your `.env` file or expose your API key.

## Running the CLI

```powershell
$env:PYTHONPATH = "src"
py -m email_assistant.cli
```

The CLI allows users to select sample emails, enter custom emails, and process multiple emails in one session.

## Running the FastAPI Application

```powershell
$env:PYTHONPATH = "src"
py -m uvicorn email_assistant.api.main:app --reload
```

The API runs at:

http://127.0.0.1:8000

### API Documentation

Swagger UI:

http://127.0.0.1:8000/docs

### API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | Checks application health |
| POST | `/api/v1/emails/process` | Analyzes an email and generates a reply |

### Sample API Request

**POST** `/api/v1/emails/process`

```json
{
  "sender_name": "Anita",
  "subject": "Charged twice for my order",
  "body": "I was charged twice for order 4821. Please fix this today, I need the money back."
}
```

### Sample API Response

```json
{
  "analysis": {
    "category": "billing",
    "sentiment": "negative",
    "urgency": "high",
    "summary": "The customer was charged twice for order 4821.",
    "key_details": [
      "Order number: 4821",
      "Reported issue: Charged twice"
    ]
  },
  "reply": {
    "subject": "Regarding your order 4821 double charge",
    "body": "Dear Anita, I am sorry to hear about the duplicate charge...",
    "needs_human_review": true
  }
}
```

*Note: The actual generated response may vary depending on the customer email and LLM output.*

## Application Workflow

1. Receive customer email.
2. Validate input using Pydantic and input guardrails.
3. Validate prompt token limits.
4. Analyze email using the analysis chain.
5. Validate analysis using Pydantic.
6. Retry once if structured output validation fails.
7. Generate a reply using predefined guidelines.
8. Validate generated reply using Pydantic and output guardrails.
9. Retry once if structured output validation fails.
10. Return the combined analysis and reply.

## Scope and Limitations

- Uses predefined sample emails and reply guidelines.
- Does not send emails automatically.
- Does not use a database or vector store.
- Does not connect to external customer support infrastructure.
- Generated replies are drafts and may require human review.
- Requires a valid Google Gemini API key and internet connectivity for LLM processing.
