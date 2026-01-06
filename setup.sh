#!/bin/bash

echo "========================================"
echo "Emergency Card System - Setup"
echo "========================================"
echo

echo "Step 1: Installing Python dependencies..."
cd backend
pip3 install -r requirements.txt
echo

echo "========================================"
echo "Setup Complete!"
echo "========================================"
echo
echo "To run the application:"
echo "1. Run './run_backend.sh' to start the backend server"
echo "2. Run './run_frontend.sh' to start the frontend server"
echo "3. Open http://localhost:3000 in your browser"
echo

# Make run scripts executable
chmod +x ../run_backend.sh
chmod +x ../run_frontend.sh

echo "Scripts are now executable!"
