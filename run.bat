@echo off
cd /d "%~dp0"
if not exist ".venv\Scripts\python.exe" (
  python -m venv .venv
  if errorlevel 1 goto fail
)
".venv\Scripts\python.exe" -m pip install -r requirements.txt
if errorlevel 1 goto fail
".venv\Scripts\python.exe" run.py
if errorlevel 1 goto fail
echo Done. Open reports to see the results.
pause
exit /b 0
:fail
echo Check Python 3.10 and your internet connection.
pause
exit /b 1
