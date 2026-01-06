# 🚀 QUICK START GUIDE

## For Windows Users:

### 1. Setup (One-time only)
Double-click: `setup.bat`

### 2. Run the App
- Double-click: `run_backend.bat` (keep this window open)
- Double-click: `run_frontend.bat` (in a NEW window)
- Open browser: http://localhost:3000

### 3. Stop the App
Press `Ctrl + C` in both windows

---

## For Mac/Linux Users:

### 1. Setup (One-time only)
```bash
chmod +x setup.sh
./setup.sh
```

### 2. Run the App
Terminal 1:
```bash
./run_backend.sh
```

Terminal 2 (NEW terminal):
```bash
./run_frontend.sh
```

Then open browser: http://localhost:3000

### 3. Stop the App
Press `Ctrl + C` in both terminals

---

## First Time Usage:

1. **Register** - Create your account with email and password
2. **Profile** - Fill in your medical information
3. **Contacts** - Add 2-3 emergency contacts
4. **Dashboard** - Download your QR code
5. **Print** - Print the QR code or save on phone

---

## Emergency Use:

1. Scan the QR code with any phone camera
2. View medical information instantly
3. Call emergency contacts with one click

---

## Troubleshooting:

### "pip not found" error?
```bash
python -m pip install -r backend/requirements.txt
```

### Port already in use?
Change port in scripts:
- Backend: Change 8000 to 8001
- Frontend: Change 3000 to 3001

### Database error?
Delete `emergency_card.db` file and restart backend

---

## Need Help?

Check `README.md` for detailed instructions

---

**📱 Keep Your Emergency Card Ready - It Could Save Your Life! 🚑**
