@echo off
echo ========================================
echo Stopping QR Health Emergency System
echo ========================================
echo.

REM Kill any Python processes running on ports 8000 and 3000
echo Stopping backend (port 8000)...
for /f "tokens=5" %%a in ('netstat -aon ^| find ":8000" ^| find "LISTENING"') do (
    echo Killing process %%a
    taskkill /F /PID %%a 2>nul
)

echo.
echo Stopping frontend (port 3000)...
for /f "tokens=5" %%a in ('netstat -aon ^| find ":3000" ^| find "LISTENING"') do (
    echo Killing process %%a
    taskkill /F /PID %%a 2>nul
)

echo.
echo ========================================
echo All servers stopped!
echo ========================================
echo.
pause
