# AI Customer Email Assistant

An AI-powered customer email assistant built using **Python, LangChain, Google Gemini, Pydantic, and FastAPI**.

The application analyzes incoming customer emails, identifies their category, sentiment, and urgency, extracts important information, and generates professional reply drafts based on predefined customer-support guidelines.

The project supports both a command-line interface (CLI) and a REST API.

## Features

- **Email Classification:** Classifies emails into billing, technical, refund, feature request, and general categories.
- **Sentiment Analysis:** Identifies positive, neutral, and negative customer sentiment.
- **Urgency Detection:** Determines whether an email has low, medium, or high urgency.
- **Information Extraction:** Generates an email summary and extracts key details.
- **AI Reply Generation:** Creates professional and context-aware email reply drafts.
- **Structured Output:** Uses Pydantic models to validate LLM responses.
- **Retry Mechanism:** Retries an LLM operation once when structured output validation or parsing fails.
- **Input Guardrails:** Validates incoming email fields and input length.
- **Output Guardrails:** Checks generated replies for empty content and predefined unsupported claims.
- **Token Guardrails:** Estimates prompt and schema token usage before sending requests to Gemini.
- **Human Review:** Flags emails that require additional human attention.
- **CLI Interface:** Processes sample emails or custom email input.
- **REST API:** Exposes email processing functionality through FastAPI.
- **Logging and Exception Handling:** Handles application errors and records relevant information.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| LangChain | LLM orchestration and prompt workflows |
| Google Gemini | Large Language Model |
| Pydantic | Data modelling and structured validation |
| FastAPI | REST API development |
| Pydantic Settings | Environment-based configuration |
| Python-dotenv | Environment variable management |
| Uvicorn | ASGI server |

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
│       ├── utils/
│       │   ├── __init__.py
│       │   ├── input_guardrails.py
│       │   ├── output_guardrails.py
│       │   └── token_guardrails.py
│       │
│       └── workflows/
│           ├── __init__.py
│           ├── analysis_chain.py
│           ├── reply_chain.py
│           └── retry.py
│
├── tests/
│   ├── test_analysis.py
│   ├── test_reply.py
│   ├── test_email_service.py
│   ├── test_guardrails.py
│   ├── test_retry_failure.py
│   ├── test_retry_success.py
│   └── test_validation_failure.py
│
├── .env
├── .env.example
├── .gitignore
├── pyproject.toml
├── requirements.txt
└── README.md
```

## Application Architecture

The application follows a modular architecture that separates API handling, business logic, LLM workflows, prompts, schemas, and utility functions.

### Email Processing Workflow

```text
                 Customer Email
                       |
                       v
                 CLI / FastAPI
                       |
                       v
                Email Service
                       |
                       v
                Input Guardrails
                       |
                       v
                Analysis Workflow
                       |
              Analysis Prompt
                       |
                       v
                 Google Gemini
                       |
                       v
              Structured Output
                       |
                       v
               Pydantic Validation
                       |
                       v
              Validated Analysis
                       |
                       v
                 Reply Workflow
                       |
                 Reply Prompt
                       |
                       v
                 Google Gemini
                       |
                       v
              Structured Output
                       |
                       v
               Pydantic Validation
                       |
                       v
                Human Review Rule
                       |
                       v
                Output Guardrails
                       |
                       v
                Email Response
```

### Main Components

**1. Configuration (`config.py`)**

- Loads application settings from environment variables.
- Uses Pydantic Settings for configuration validation.
- Uses `lru_cache` to reuse the settings instance.

**2. LLM Model (`models/llm.py`)**

- Initializes the Google Gemini chat model.
- Reads the model configuration and API key from settings.
- Uses caching to reuse the initialized LLM instance.

**3. Schemas (`models/schemas.py`)**

Defines Pydantic models:

- `EmailInput` – incoming customer email.
- `EmailAnalysis` – classification and analysis result.
- `ReplyDraft` – generated reply.
- `EmailResponse` – combines analysis and reply.

**4. Prompts (`prompts/`)**

- `analysis_prompt.py` – defines instructions for analyzing customer emails.
- `reply_prompt.py` – defines instructions for generating professional replies.

Uses `ChatPromptTemplate` to create role-based prompts with dynamic input values.

**5. Workflows (`workflows/`)**

- `analysis_chain.py` – executes the email analysis chain.
- `reply_chain.py` – executes the reply generation chain.
- `retry.py` – implements retry logic for invalid structured responses.

The workflows use LangChain Expression Language (LCEL) to connect prompt templates, token validation, structured LLM output, and response processing.

**6. Utilities (`utils/`)**

- `input_guardrails.py` – validates incoming email data.
- `output_guardrails.py` – validates generated reply content.
- `token_guardrails.py` – estimates prompt and schema token usage and processes structured LLM responses.

**7. Services (`services/email_service.py`)**

Acts as the main business-logic orchestration layer.

It coordinates input validation, email analysis, reply generation, output validation, and the final response.

**8. Exceptions (`exceptions/custom_exceptions.py`)**

Defines custom application exceptions for structured output failures, retry exhaustion, input/output guardrail violations, and token-related failures.

**9. CLI (`cli/`)**

Provides a command-line interface to process sample emails and custom customer emails.

**10. API (`api/main.py`)**

Provides REST endpoints using FastAPI and handles application exceptions with appropriate HTTP responses.

## Environment Setup

### 1. Clone the repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd customer-email-assistant
```

### 2. Create a virtual environment

```bash
py -m venv .venv
```

### 3. Activate the virtual environment

**Windows PowerShell:**

```powershell
.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
py -m pip install -r requirements.txt
```

### 5. Configure environment variables

Create a `.env` file in the project root.

```env
GOOGLE_API_KEY=your_gemini_api_key
MODEL_NAME=gemini-3.5-flash-lite
TEMPERATURE=0.2
MAX_INPUT_TOKENS=30000
MAX_OUTPUT_TOKENS=2000
```

Replace `your_gemini_api_key` with your actual Google Gemini API key.

Never commit the `.env` file to GitHub.

## Running the Application

### 1. Command-Line Interface

Set the Python source path:

**Windows PowerShell:**

```powershell
$env:PYTHONPATH = "src"
```

Run the CLI:

```powershell
py -m email_assistant.cli
```

The CLI allows users to process sample emails and enter custom email information.

The application displays the analysis and generated reply.

### 2. FastAPI Application

Set the Python source path:

```powershell
$env:PYTHONPATH = "src"
```

Start the API server:

```powershell
py -m uvicorn email_assistant.api.main:app --reload
```

The application runs at:

```text
http://127.0.0.1:8000
```

### API Documentation

FastAPI automatically provides interactive API documentation.

```text
http://127.0.0.1:8000/docs
```

## API Endpoints

### 1. Health Check

**Endpoint:** `GET /health`

Checks whether the application is running.

Example response:

```json
{
  "status": "healthy"
}
```

### 2. Process Customer Email

**Endpoint:** `POST /api/v1/emails/process`

Accepts customer email details and returns the email analysis and generated reply.

Example request:

```json
{
  "sender_name": "Anita",
  "subject": "Charged twice for my order",
  "body": "I was charged twice for order 4821. Please fix this today, I need the money back."
}
```

Example response:

```json
{
  "analysis": {
    "category": "billing",
    "sentiment": "negative",
    "urgency": "high",
    "summary": "The customer reports being charged twice for order 4821 and requests a resolution.",
    "key_details": [
      "Order ID: 4821",
      "Duplicate charge",
      "Customer requests a resolution"
    ]
  },
  "reply": {
    "subject": "Re: Charged twice for my order",
    "body": "Hi Anita, ...",
    "needs_human_review": true
  }
}
```

*Note: The generated reply content may vary between LLM requests.*

### HTTP Status Codes

| Status Code | Description |
|---|---|
| 200 | Email processed successfully |
| 400 | Input guardrail validation failure |
| 413 | Configured token limit exceeded |
| 422 | Request body validation failure |
| 500 | Internal application or token-counting error |
| 502 | LLM structured output or generation failure |

## Validation and Retry Mechanism

The application uses Pydantic to validate structured LLM responses against predefined schemas.

The analysis and reply workflows use structured output with `include_raw=True` to access the raw model response, parsed result, and parsing error.

When structured output validation or parsing fails:

1. The application captures the error.
2. It builds validation feedback.
3. It passes the feedback into the next prompt invocation.
4. The LLM is called one more time.
5. If the second attempt also fails, a retry-exhaustion exception is raised.

The application allows a maximum of two attempts per operation: the initial attempt and one retry.

## Guardrails

### Input Guardrails

Validate customer email fields and enforce the configured email body length restriction before processing.

### Output Guardrails

Check that the generated reply has a non-empty subject and body and does not contain predefined unsupported claims.

### Token Guardrails

Estimate prompt and schema token usage before invoking the LLM. Reject requests that exceed the configured input token budget.

Token usage metadata from the raw LLM response is also logged when available.

## Human Review

The reply workflow marks an email for human review when:

- The email urgency is high.
- The email category is billing.
- The email category is refund.

This helps identify emails that may require additional attention before sending a response.

## Testing

The project includes standalone Python test scripts for:

- Email analysis.
- Reply generation.
- Email service processing.
- Input and output guardrails.
- Successful retry behaviour.
- Retry exhaustion.
- Structured output validation failures.

Run individual tests from the project root:

```powershell
$env:PYTHONPATH = "src"

py tests/test_guardrails.py
py tests/test_retry_success.py
py tests/test_retry_failure.py
py tests/test_validation_failure.py
py tests/test_email_service.py
```

The analysis and reply tests require a valid Gemini API key because they invoke the LLM.

## Design Considerations

- Separate analysis and reply workflows for better modularity.
- Use Pydantic schemas to enforce structured application data.
- Use environment-based configuration to avoid hardcoding credentials.
- Use custom exceptions to distinguish application failure types.
- Use LangChain LCEL to compose processing stages.
- Use a service layer to coordinate the complete email-processing workflow.
- Keep customer email processing separate from actual email sending.

## Limitations

- Uses predefined sample emails and reply guidelines.
- Does not send emails to customers.
- Does not use a database or persistent email storage.
- Does not use embeddings or vector databases.
- Requires an active Gemini API connection for LLM operations.
- Generated replies should be reviewed by a human before being sent when necessary.

## Future Improvements

- Integrate an email provider for retrieving and sending emails.
- Add persistent storage for processed email records.
- Introduce more comprehensive evaluation scenarios.
- Improve semantic validation of generated replies.
- Add authentication and authorization for API access.
- Add monitoring and production deployment capabilities.

---

**Project:** AI Customer Email Assistant

**Core Technologies:** Python | LangChain | Google Gemini | Pydantic | FastAPI
