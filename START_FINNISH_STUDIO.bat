@echo off
setlocal EnableExtensions
title Finnish Language Learning Studio
cd /d "%~dp0"

echo.
echo ============================================================
echo          FINNISH LANGUAGE LEARNING STUDIO
echo ============================================================
echo.

where py >nul 2>nul
if errorlevel 1 (
  echo [ERROR] Python launcher was not found. Install Python 3.11 or 3.12.
  pause
  exit /b 1
)
where node >nul 2>nul
if errorlevel 1 (
  echo [ERROR] Node.js was not found. Install Node.js 20 or newer.
  pause
  exit /b 1
)

if not exist "backend\.venv\Scripts\python.exe" (
  echo [1/5] Creating Python virtual environment...
  py -3.11 -m venv backend\.venv
  if errorlevel 1 (
    echo Python 3.11 was unavailable. Trying the default Python...
    py -m venv backend\.venv
    if errorlevel 1 goto :fail
  )
)

echo [2/5] Installing backend dependencies...
call backend\.venv\Scripts\python.exe -m pip install --upgrade pip
call backend\.venv\Scripts\python.exe -m pip install -r backend\requirements.txt
if errorlevel 1 goto :fail

if not exist "frontend\node_modules" (
  echo [3/5] Installing frontend dependencies...
  pushd frontend
  call npm install
  if errorlevel 1 (popd & goto :fail)
  popd
)

echo [4/5] Starting API...
start "Finnish Studio API" cmd /k "cd /d "%~dp0backend" && .venv\Scripts\python.exe -m uvicorn app.main:app --reload --host 127.0.0.1 --port 8000"

timeout /t 3 /nobreak >nul
echo [5/5] Starting web application...
start "Finnish Studio Web" cmd /k "cd /d "%~dp0frontend" && npm run dev -- --host 127.0.0.1"

timeout /t 4 /nobreak >nul
start "" "http://localhost:5173"
echo.
echo Finnish Language Learning Studio is starting.
echo Web: http://localhost:5173
echo API: http://localhost:8000/docs
echo.
exit /b 0

:fail
echo.
echo [ERROR] Setup failed. Check the error above.
pause
exit /b 1
