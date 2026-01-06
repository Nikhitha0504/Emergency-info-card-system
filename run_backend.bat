@echo off
echo ========================================
echo Starting Emergency Card Backend Server
echo ========================================
echo.
echo Backend will start on: http://localhost:8000
echo API docs available at: http://localhost:8000/docs
echo.
echo Press Ctrl+C to stop the server
echo.

cd backend
python main.py
