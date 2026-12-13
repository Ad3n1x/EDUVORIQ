# EDUVORIQ AI Assistant Setup

The built-in assistant is available from the signed-in user's menu as **6. EDUVORIQ AI Assistant**.

## Provider configuration

The assistant tries Groq first and Gemini second. Configure one or both API keys as environment variables before starting EDUVORIQ:

### Windows PowerShell

```powershell
$env:GROQ_API_KEY="your-groq-api-key"
$env:GEMINI_API_KEY="your-gemini-api-key"
python main.py
```

### macOS / Linux

```bash
export GROQ_API_KEY="your-groq-api-key"
export GEMINI_API_KEY="your-gemini-api-key"
python main.py
```

Optional model overrides:

- `GROQ_MODEL` defaults to `llama-3.3-70b-versatile`.
- `GEMINI_MODEL` defaults to `gemini-2.0-flash`.

No additional Python HTTP package is required; the service uses Python's standard library.

## What the assistant knows

Its product instructions are maintained in `config/assistant_prompt.py`. They describe EDUVORIQ's current Python CLI structure, account and school workflows, role and permission model, student and parent workflows, academic modules, learning management, assignments, quizzes, attendance, results, progression, finance, communication, reports, and accessibility features.

Update that prompt when application features change. Keep it aligned with the actual code.

## Data and privacy boundary

This version answers product and learning questions using the built-in product knowledge. It does **not** query live student, parent, staff, finance, attendance, or results records. It must not invent school data or bypass school permissions. Live record lookup should only be added through permission-checked application methods and school-scoped queries.

Conversation history is kept in memory for the current chatbot session and is not written to the database.
