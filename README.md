# ATHLIX

A graduation project for a training platform covering boxing,
football, and cycling.

## Current progress

- The homepage loads sports from /api/sports.
- Athletes can preview their sport, experience level, and available training days.
- FastAPI validates profile details through /api/profile/preview.
- The backend check is available at /api/health.
- Profile storage, accounts, training plans, and coach features are planned.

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