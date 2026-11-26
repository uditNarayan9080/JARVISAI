@echo off
setlocal

for /f "delims=" %%P in ('py -3.13 -c "import os, sys; print(os.path.join(os.path.dirname(sys.executable), 'pythonw.exe'))" 2^>nul') do set "PYTHONW=%%P"

if not defined PYTHONW (
    echo Python 3.13 was not found. Install it or run JARVIS with your Python environment.
    pause
    exit /b 1
)

if not exist "%PYTHONW%" (
    echo Could not find pythonw.exe at "%PYTHONW%".
    pause
    exit /b 1
)

start "" "%PYTHONW%" "%~dp0voice_ai.py"
