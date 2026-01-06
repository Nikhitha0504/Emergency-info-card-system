#!/bin/bash

echo "========================================"
echo "Starting Emergency Card Frontend"
echo "========================================"
echo
echo "Frontend will start on: http://localhost:3000"
echo "Open this URL in your browser to use the app"
echo
echo "Press Ctrl+C to stop the server"
echo

cd frontend
python3 -m http.server 3000
