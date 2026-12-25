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
- CLI interface for processing sample or custom emails.
- FastAPI endpoints for email processing and health checks.
- Human review flag for cases requiring intervention.

## Tech Stack

- Python
- LangChain
- Google Gemini
- Pydantic
- FastAPI
- Uvicorn
- python-dotenv

## Project Structure

```text
customer-email-assistant/
├── src/
│   └── email_assistant/
│       ├── __init__.py
│       ├── config.py
│       ├── schemas.py
│       ├── data.py
│       ├── prompts/
│       ├── chains/
│       ├── cli.py
│       └── api/
│           └── main.py
├── tests/
├── .env.example
├── .gitignore
├── pyproject.toml
├── requirements.txt
└── README.md
```

## Setup Instructions

### 1. Clone the repository

```bash
git clone [YOUR_GITHUB_REPOSITORY_URL]
cd customer-email-assistant
```

### 2. Create a virtual environment

```bash
py -m venv .venv
```

### 3. Activate the virtual environment

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
py -m pip install -r requirements.txt
```

### 5. Configure environment variables

Create a `.env` file in the project root:

```env
GOOGLE_API_KEY=your_google_api_key
```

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

`http://127.0.0.1:8000`

### API Documentation

Swagger UI:

`http://127.0.0.1:8000/docs`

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
    "subject": "Re: Charged twice for my order",
    "body": "Dear Anita, I am sorry to hear about the duplicate charge...",
    "needs_human_review": true
  }
}
```

## Application Workflow

1. Receive customer email.
2. Analyze email using the analysis chain.
3. Validate analysis using Pydantic.
4. Retry once if validation fails.
5. Generate a reply using predefined guidelines.
6. Validate the generated reply.
7. Retry once if validation fails.
8. Return the combined analysis and reply.

## Scope and Limitations

- Uses predefined sample emails and reply guidelines.
- Does not send emails automatically.
- Does not use a database or vector store.
- Does not connect to external customer support infrastructure.
- Generated replies are drafts and may require human review.
