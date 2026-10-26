# ATHLIX

A graduation project for a training platform covering boxing,
football, and cycling.

## Current progress

The homepage loads sports from /api/sports.
Selecting a sport updates the page using JavaScript.
The backend check is available at /api/health.
Athlete and coach features are planned.

## Setup instructions — Windows PowerShell

Requires Python 3.14, Git, and access to this repository.

```powershell
git clone https://github.com/simo-moh07/athlix.git
cd athlix
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m uvicorn main:app --reload
```

Open http://127.0.0.1:8000 in your browser.

Press Ctrl+C in the terminal to stop the server.