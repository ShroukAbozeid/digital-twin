# Shrouq's Digital Twin

A Gradio chatbot that represents Shrouq and answers questions about her career, background, skills, and experience. It uses an OpenAI model with profile context loaded from `summary.txt` and `linkedin.pdf`.

The assistant can also:

- Record contact details after the user explicitly provides an email address.
- Save questions it cannot answer so they can be reviewed later.
- Send Pushover notifications when contact details or unanswered questions are recorded.

## Requirements

- Python 3.10 or later
- An OpenAI API key with access to the model configured in `app.py` (`gpt-5.4-mini`)

## Setup

Run these commands from the repository root:

```bash
python -m venv .venv
```

Activate the virtual environment:

```bash
# macOS / Linux
source .venv/bin/activate

# Windows PowerShell
.venv\Scripts\Activate.ps1
```

Install the dependencies:

```bash
python -m pip install -r requirements.txt
```

Create a `.env` file in the repository root and add your API key:

```dotenv
OPENAI_API_KEY=your_openai_api_key
```

To receive Pushover notifications when the tools record information, also add:

```dotenv
PUSHOVER_USER=your_pushover_user_key
PUSHOVER_TOKEN=your_pushover_application_token
```

Keep `.env` private; it is excluded from Git.

## Run

With the virtual environment activated, start the app from the repository root:

```bash
python app.py
```

Open the local URL printed by Gradio in your browser (normally <http://127.0.0.1:7860>).

## Profile content

`context.py` reads both profile files when the app starts:

- `summary.txt` — concise facts about the person represented.
- `linkedin.pdf` — additional profile context extracted from the PDF.

Keep these files in the repository root. Update them to change the information available to the assistant, then restart the app.

## Recorded data

When the corresponding tools are used, the app appends:

- Contact details to `user_details.json` (one JSON object per line).
- Unanswered questions to `unknown_questions.txt` (one question per line).

These files are ignored by Git. Handle them as private user data.

## Tests

Run the chat/tool regression tests with:

```bash
python -m unittest tests.test_app -v
```
