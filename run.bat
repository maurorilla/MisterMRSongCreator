@echo off
cd /d "%~dp0"
if not exist venv (
  echo Run setup.bat first to create the venv.
  pause
  exit /b 1
)
call venv\Scripts\activate.bat
echo Starting MisterMR Song Creator at http://localhost:833
echo.
python app.py
pause
