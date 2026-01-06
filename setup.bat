@echo off
echo ========================================
echo Emergency Card System - Setup
echo ========================================
echo.

echo Step 1: Installing Python dependencies...
cd backend
pip install -r requirements.txt
echo.

echo ========================================
echo Setup Complete!
echo ========================================
echo.
echo To run the application:
echo 1. Run 'run_backend.bat' to start the backend server
echo 2. Run 'run_frontend.bat' to start the frontend server
echo 3. Open http://localhost:3000 in your browser
echo.
pause
