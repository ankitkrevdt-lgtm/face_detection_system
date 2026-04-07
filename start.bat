@echo off
title Face Attendance Empire - Control Panel
color 0A
cls
echo.
echo ================================================
echo    FACE ATTENDANCE SYSTEM - ALL SERVICES
echo ================================================
echo.

REM Kill old processes
taskkill /f /im python.exe /t >nul 2>&1
taskkill /f /im uvicorn.exe /t >nul 2>&1
timeout /t 2 >nul

echo [1/7] Starting DELETE service ^(port 8001^)...
start /min cmd /k "title DELETE ^(8001^) && cd /d %%~dp0 && uvicorn delete:app --port 8001 --host 0.0.0.0"

echo [2/7] Starting REGISTER service ^(port 8002^)...
start /min cmd /k "title REGISTER ^(8002^) && cd /d %%~dp0 && uvicorn register:app --port 8002 --host 0.0.0.0"

echo [3/7] Starting TRAIN service ^(port 8003^)...
start /min cmd /k "title TRAIN ^(8003^) && cd /d %%~dp0 && uvicorn train_model:app --port 8003 --host 0.0.0.0"

echo [4/7] Starting UTILS service ^(port 8004^)...
start /min cmd /k "title UTILS ^(8004^) && cd /d %%~dp0 && uvicorn utils:app --port 8004 --host 0.0.0.0"

echo [5/7] Starting RECORDS service ^(port 8005^)...
start /min cmd /k "title RECORDS ^(8005^) && cd /d %%~dp0 && uvicorn view_records:app --port 8005 --host 0.0.0.0"

echo [6/7] Starting ATTENDANCE service ^(port 8006^)...
start /min cmd /k "title ATTENDANCE ^(8006^) && cd /d %%~dp0 && uvicorn attendance:app --port 8006 --host 0.0.0.0"

echo [7/7] Starting MASTER DASHBOARD ^(port 8000^)...
start /min cmd /k "title MASTER ^(8000^) && cd /d %%~dp0 && uvicorn manage:app --port 8000 --host 0.0.0.0 --reload"

echo.
echo Waiting for services to start...
timeout /t 8 >nul

echo.
echo ================================================
echo 🎉 ALL SERVICES LIVE!
echo ================================================
echo 🔗 Master Dashboard: http://localhost:8000
echo 👤 Register:          http://localhost:8002
echo 🎥 Live Attendance:  http://localhost:8006
echo 📋 Records:          http://localhost:8005
echo ================================================
start http://localhost:8000
echo.
echo Keep this window open ^(close to stop all services^)
pause
