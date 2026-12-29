# ATHLIX

ATHLIX is a university graduation project: a sports training platform designed to help athletes without a personal coach organize their training and monitor their progress.

The platform currently supports **Boxing, Football, and Cycling**.

## Objectives

- Provide independent athletes with a platform to organize their training.
- Generate personalized weekly training recommendations based on sport, experience level, and available training days.
- Allow athletes to create and manage training programs.
- Help athletes record completed workouts and monitor their progress.

## Technologies

- **Backend:** Python, FastAPI
- **Database:** MySQL
- **Frontend:** HTML, CSS, JavaScript
- **Development environment:** XAMPP, Visual Studio Code
- **Version control:** Git and GitHub

## Implemented Features

- User registration and login with password hashing and authentication.
- Athlete profiles with sport, experience level, and available training days.
- Dashboard with profile completion information.
- Personalized weekly training recommendations using a predefined rule-based recommendation engine.
- Training schedules containing exercises, durations, intensity levels, and rest days.
- Creation and viewing of training programs.
- Workout logging and workout history.
- Editing and deleting workout records.
- Progress statistics, including total workouts, training time, weekly activity, and average workouts per week.
- Responsive landing page and dashboard interface.

**Note:** The recommendation engine uses predefined rules and training templates. It does not currently use a generative AI model.

## Project Structure

```text
athlix/
├── app/
│   ├── core/          # Application settings and security
│   ├── database/      # MySQL connection and database operations
│   ├── models/        # Pydantic data models
│   ├── routers/       # API and page routes
│   ├── services/      # Training recommendation engine
│   └── main.py        # Application entry point
├── static/            # CSS and JavaScript files
├── index.html         # Landing page
├── login.html
├── register.html
├── dashboard.html
├── profile.html
├── requirements.txt
└── README.md
```

## Installation

### Requirements

- Python 3.14
- Git
- XAMPP with MySQL
- A modern web browser

### 1. Clone the repository

```powershell
git clone https://github.com/simo-moh07/athlix.git
cd athlix
```

### 2. Create a virtual environment

```powershell
python -m venv .venv
```

### 3. Install dependencies

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

## Database Setup

1. Open the XAMPP Control Panel.
2. Start MySQL.
3. Start Apache if you want to use phpMyAdmin.
4. Open `http://localhost/phpmyadmin`.
5. Create a database named `athlix`.

Alternatively, execute:

```sql
CREATE DATABASE IF NOT EXISTS athlix
    CHARACTER SET utf8mb4
    COLLATE utf8mb4_unicode_ci;
```

The application initializes its required database tables when it starts. No manual table creation should be necessary.

## Configuration

Create a `.env` file in the project root directory:

```env
DB_HOST=localhost
DB_PORT=3306
DB_USER=root
DB_PASSWORD=
DB_NAME=athlix
SECRET_KEY=replace_with_a_random_key
```

Generate a secure secret key using:

```powershell
python -c "import secrets; print(secrets.token_hex(32))"
```

Replace the example `SECRET_KEY` with the generated value.

**Important:** Keep your `.env` file private. Never commit database credentials or secret keys to GitHub.

## Running the Application

1. Make sure MySQL is running in XAMPP.
2. Open PowerShell in the project directory.
3. Activate the virtual environment:

```powershell
.\.venv\Scripts\Activate.ps1
```

4. Start the FastAPI server:

```powershell
uvicorn app.main:app --reload
```

When the server starts successfully, open:

- **Website:** http://127.0.0.1:8000
- **API documentation:** http://127.0.0.1:8000/docs

Press `Ctrl+C` in the terminal to stop the server.

## Future Improvements

- AI-assisted training recommendations.
- Coach accounts and coach-athlete interaction.
- Mobile application.


## Team

**GROUP 61**

- **Khalil Koraichi:20232022092**
- **Mohammed Atraoui:20222022563**
- **Salah Eddine Camel:20232022025**
- **Marouane Maataoui:20222022590**
- **Ayoub Ezzaya:20222022591**
- **Walid Rokk:20232022091**