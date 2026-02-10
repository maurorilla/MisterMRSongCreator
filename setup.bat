@echo off
cd /d "%~dp0"
echo Creating Python venv...
if not exist venv (
  python -m venv venv
) else (
  echo venv already exists.
)
echo.
echo Activating venv and installing dependencies...
call venv\Scripts\activate.bat
pip install -r requirements.txt
echo.
echo Setup complete. Use run.bat to start the app.
pause
