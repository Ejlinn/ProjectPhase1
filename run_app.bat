@echo off
rem Starts the web app. Run setup.bat first (once).
cd /d "%~dp0"
if not exist venv\Scripts\python.exe (
    echo The virtual environment is missing. Run setup.bat first.
    pause
    exit /b 1
)
if not exist instance\epa_data.db (
    if exist data\seed\epa_seed.db (
        echo No database yet. Copying the starter data ^(Kentucky and West Virginia, 2024-2025^)...
        if not exist instance mkdir instance
        copy /Y data\seed\epa_seed.db instance\epa_data.db >nul
    )
)
echo Starting epaData Explorer at http://127.0.0.1:5000
venv\Scripts\python.exe app.py
pause
