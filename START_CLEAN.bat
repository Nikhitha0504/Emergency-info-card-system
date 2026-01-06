@echo off
echo ========================================
echo QR Health Emergency System - CLEAN START
echo ========================================
echo.
echo Stopping any existing servers...
echo.

REM Kill any Python processes running on ports 8000 and 3000
for /f "tokens=5" %%a in ('netstat -aon ^| find ":8000" ^| find "LISTENING"') do taskkill /F /PID %%a 2>nul
for /f "tokens=5" %%a in ('netstat -aon ^| find ":3000" ^| find "LISTENING"') do taskkill /F /PID %%a 2>nul

echo All existing servers stopped.
echo.
echo Starting fresh servers...
echo.
timeout /t 2 /nobreak >nul

REM Start backend in new window
start "QR Health System - Backend (Port 8000)" cmd /k "cd backend && python main.py"

REM Wait 3 seconds for backend to start
timeout /t 3 /nobreak >nul

REM Start frontend in new window  
start "QR Health System - Frontend (Port 3000)" cmd /k "cd frontend && python -m http.server 3000"

REM Wait 2 seconds for frontend to start
timeout /t 2 /nobreak >nul

REM Open browser
start http://localhost:3000

echo.
echo ========================================
echo SERVERS ARE RUNNING!
echo ========================================
echo.
echo Backend:  http://localhost:8000
echo Frontend: http://localhost:3000
echo.
echo Your browser will open automatically.
echo.
echo ⚠️ IMPORTANT: Keep both command windows open!
echo ⚠️ To stop: Close both command windows or press Ctrl+C
echo.
echo If you see "Logged out successfully":
echo 1. Close ALL command windows
echo 2. Run this script again
echo.
pause
