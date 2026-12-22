@echo off
cd /d "%~dp0"
if not exist ".venv\Scripts\python.exe" py -3.11 -m venv .venv
if errorlevel 1 goto failed
.venv\Scripts\python.exe -m pip install -r requirements.txt
if errorlevel 1 goto failed
echo Open http://127.0.0.1:8015 in your browser.
.venv\Scripts\python.exe -m uvicorn app.api:app --host 127.0.0.1 --port 8015
exit /b
:failed
echo Install Python 3.11 and check installation errors.
pause
