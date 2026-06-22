@echo off
REM Start the backend server locally on Windows (no Docker)
REM Make sure you have created a .env file from .env.example

cd /d "%~dp0"

REM Activate virtual environment
if exist ".venv\Scripts\activate.bat" (
    call .venv\Scripts\activate.bat
) else (
    echo Virtual environment not found. Run: python -m venv .venv
    exit /b 1
)

REM Run database migrations (optional - uncomment when ready)
REM alembic upgrade head

echo Starting backend server at http://localhost:8000
echo Press Ctrl+C to stop

uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
