@echo off
echo ========================================
echo QR Health Emergency System
echo ========================================
echo.
echo Starting Backend and Frontend servers...
echo.
echo Backend: http://localhost:8000
echo Frontend: http://localhost:3000
echo.
echo ⚠️ Two command windows will open
echo ⚠️ Keep both windows open while using the app
echo.
echo Press Ctrl+C in each window to stop servers
echo.
pause

REM Start backend in new window
start "Emergency System - Backend" cmd /k "cd backend && python main.py"

REM Wait 3 seconds for backend to start
timeout /t 3 /nobreak >nul

REM Start frontend in new window
start "Emergency System - Frontend" cmd /k "cd frontend && python -m http.server 3000"

REM Wait 2 seconds for frontend to start
timeout /t 2 /nobreak >nul

REM Open browser
start http://localhost:3000

echo.
echo ========================================
echo Both servers are starting...
echo Your browser will open automatically
echo ========================================
echo.
echo If browser doesn't open, go to:
echo http://localhost:3000
echo.
pause
