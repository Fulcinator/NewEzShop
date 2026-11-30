# FastAPI MVC Project


## Setup


1. Create a virtualenv and install dependencies:

```bash
python -m venv .venv
source .venv/bin/activate # on Windows: .venv\\Scripts\\activate
pip install -r requirements.txt
```

2. Initialize the database:

```bash
pip install sqlalchemy[asyncio]
python init_db.py
```

3. Run the application:
```bash
uvicorn main:app --reload
```

## API Documentation
You can find the swagger in the corresponding file.

```bash
    http://127.0.0.1:8000/docs
```

## Running Tests
To run the tests, use the command:

```bash
    pytest .\tests\<your test path>
```

To run the tests with coverage report, use the command:

```bash
    pytest --cov=app .\tests\<your test path>
```

## Access to Claude Code

1. Check your email and accept the invitation.

   <img src="email-claude.png" alt="Claude invitation email" width="300">

2. Log in with your Google account or the email you provided.

3. Open Visual Studio Code and install the **Claude Code for VS Code** extension.

   <img src="extension.png" alt="Claude Code extension in the VS Code marketplace" width="600">

4. Open the Claude Code extension by clicking the spark icon or **✻ Claude Code** in the status bar.

5. Select the **Anthropic Console (no API key)** option.

   <img src="claude-options.png" alt="Claude Code login options" width="300">

6. Select the workspace **UC-Claude**.

7. Click **Authorize**.

8. Check that you can use Claude in the VS Code chat.

   <img src="claude-chat.png" alt="Claude Code chat working in VS Code" width="300">

9. Click on the model and select **Sonnet**

   <img src="claude-model.png" alt="Claude Code chat working in VS Code" width="500">