@echo off
setlocal EnableExtensions
title ARIES - Local Launcher
cd /d "%~dp0" || goto :failed

echo ========================================
echo   ARIES - Local Development Launcher
echo ========================================

if not exist "pyproject.toml" goto :wrong_folder
if not exist "app\api.py" goto :wrong_folder
if not exist "frontend\package.json" goto :wrong_folder

where uv >nul 2>&1
if errorlevel 1 (
    echo ERROR: uv is not installed or not on PATH.
    echo Install it from https://docs.astral.sh/uv/getting-started/installation/
    goto :failed
)
where node >nul 2>&1
if errorlevel 1 (
    echo ERROR: Install Node.js 22.12 or newer from https://nodejs.org/
    goto :failed
)
where npm >nul 2>&1
if errorlevel 1 (
    echo ERROR: npm was not found on PATH.
    goto :failed
)
where curl.exe >nul 2>&1
if errorlevel 1 (
    echo ERROR: curl.exe is required for server readiness checks.
    goto :failed
)
if not defined GROQ_API_KEY if not exist ".env" (
    echo ERROR: Create a .env file in the ARIES root folder.
    echo Add GROQ_API_KEY=your_groq_api_key
    echo Get your key from https://console.groq.com/keys
    goto :failed
)

echo [1/4] Synchronizing Python dependencies...
uv sync
if errorlevel 1 goto :failed

echo [2/4] Checking frontend dependencies...
if not exist "frontend\node_modules\.bin\vite.cmd" (
    pushd "frontend" || goto :failed
    if exist "package-lock.json" (
        call npm ci
    ) else (
        call npm install
    )
    if errorlevel 1 (
        popd
        goto :failed
    )
    popd
)

echo [3/4] Starting FastAPI backend...
start "ARIES Backend" /D "%CD%" cmd /k "uv run uvicorn app.api:app --reload --host 127.0.0.1 --port 8000"

echo Waiting for backend...
call :wait_url http://127.0.0.1:8000/health
if errorlevel 1 (
    echo ERROR: Backend did not become ready. Check the ARIES Backend window.
    goto :failed
)

echo [4/4] Starting React frontend...
start "ARIES Frontend" /D "%CD%\frontend" cmd /k "npm run dev -- --host 127.0.0.1 --port 5173 --strictPort"
call :wait_url http://127.0.0.1:5173/
if errorlevel 1 (
    echo ERROR: Frontend did not become ready. Check the ARIES Frontend window.
    goto :failed
)

echo.
echo ARIES is running!
echo Frontend: http://127.0.0.1:5173/
echo Backend:  http://127.0.0.1:8000/
echo API docs: http://127.0.0.1:8000/docs
start "" "http://127.0.0.1:5173/"
echo To stop ARIES, press Ctrl+C in both server windows.
exit /b 0

:wait_url
for /L %%I in (1,1,45) do (
    curl.exe --silent --fail --max-time 2 "%~1" >nul 2>&1 && exit /b 0
    timeout /t 2 /nobreak >nul
)
exit /b 1

:wrong_folder
echo ERROR: Place this BAT file in the ARIES project root.
echo It must be next to pyproject.toml, app and frontend.
:failed
echo.
echo Launcher stopped. Review the messages above.
pause
exit /b 1
