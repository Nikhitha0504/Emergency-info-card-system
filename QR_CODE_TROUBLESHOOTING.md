# 🔧 QR CODE TROUBLESHOOTING GUIDE

## Issue: "Emergency card not found or inactive"

This error appears when:
1. The profile wasn't saved correctly
2. The database was deleted/reset
3. The QR code has an old/invalid profile ID

---

## 🎯 QUICK FIX (Do This First):

### Step 1: Delete Your Current Profile
**Important:** The old profile has a broken QR code. We need to recreate it.

```sql
# If you have access to the database:
DELETE FROM emergency_profiles WHERE user_id = 'your_user_id';
```

**OR** delete the database file and start fresh:
```bash
# Stop the backend server (Ctrl+C)
# Delete the database file
rm backend/emergency_card.db

# Restart backend
cd backend
python main.py
```

### Step 2: Re-register (if you deleted database)
- Register with same or new email
- You'll need a fresh account

### Step 3: Create Profile Again
1. Login
2. Click **"Profile"**
3. Fill ALL information
4. Click **"Save Profile"**
5. Go to **"Dashboard"**
6. **NEW QR code should appear**

### Step 4: Test QR Code
1. Right-click QR code → "Open in new tab"
2. OR download and scan with phone
3. Should show your emergency card

---

## ✅ How to Know QR Code is Working:

### Test 1: Check Profile ID
1. Save your profile
2. Check backend console - you should see:
```
✅ Profile found: <some-long-id>
```

### Test 2: Manual URL Test
1. After saving profile, copy the profile ID from dashboard or database
2. Open: `http://localhost:8000/emergency/<profile-id>`
3. Should show your emergency card

### Test 3: QR Code Scan
1. Download QR code from dashboard
2. Scan with phone camera or QR scanner
3. Should open emergency card page

---

## 🔍 DEBUGGING STEPS:

### Check 1: Backend Console
When you save profile, you should see:
```
✅ Profile created/updated with ID: <id>
```

### Check 2: Database
If you have SQLite Browser:
1. Open `backend/emergency_card.db`
2. Check `emergency_profiles` table
3. Look for your profile with correct `user_id`

### Check 3: QR Code URL
The QR code should contain:
```
http://localhost:8000/emergency/<valid-profile-id>
```

NOT:
```
http://localhost:8000/emergency/None
http://localhost:8000/emergency/undefined
```

---

## 🛠️ COMPLETE RESET (If Nothing Works):

### Method 1: Database Reset (Recommended)

```bash
# 1. Stop backend (Ctrl+C)

# 2. Delete database
cd backend
rm emergency_card.db

# 3. Restart backend
python main.py

# 4. Re-register and create profile
```

### Method 2: Fresh Install

```bash
# 1. Stop all servers
run STOP_SERVERS.bat

# 2. Delete database
del backend\emergency_card.db

# 3. Start fresh
run START_CLEAN.bat

# 4. Register new account
# 5. Create profile
# 6. Test QR code
```

---

## 📋 STEP-BY-STEP: Creating Profile Correctly

### Step 1: Make Sure Backend is Running
```
INFO: Uvicorn running on http://0.0.0.0:8000
```

### Step 2: Login to Your Account
- Use your registered email/password

### Step 3: Click "Profile" Tab
- Top navigation bar

### Step 4: Fill Required Fields
**MUST HAVE:**
- Blood Group (required for QR code to work well)
- At least one field filled (age, name, etc.)

**RECOMMENDED:**
- All personal info
- All medical conditions
- All allergies
- Current medications

### Step 5: Click "Save Profile"
- Wait for success message
- Should see: "Profile saved successfully!"

### Step 6: Check Backend Console
Should print:
```
🔍 Creating/updating profile for user: <email>
✅ Profile ID: <long-uuid>
```

### Step 7: Go to Dashboard
- Click "Dashboard" in top nav
- Should see QR code appear

### Step 8: Test QR Code
**Method A - Quick Test:**
- Right-click QR code
- "Copy image address"
- Paste in new browser tab
- Should show emergency card

**Method B - Real Test:**
- Click "Download QR Code"
- Scan with phone
- Should open emergency card page

---

## ⚠️ COMMON MISTAKES:

### Mistake 1: Not Saving Profile
- You registered but didn't fill profile form
- Fix: Go to Profile → Fill → Save

### Mistake 2: Backend Not Running
- QR code exists but backend is off
- Fix: Start backend first

### Mistake 3: Old Cached QR Code
- Browser showing old QR code
- Fix: Hard refresh (Ctrl+Shift+R)

### Mistake 4: Wrong URL in QR
- QR has localhost but accessing from phone
- Fix: Use your computer's IP (e.g., 192.168.1.5:8000)

---

## 🎯 VERIFICATION CHECKLIST:

Before scanning QR code, verify:

- [ ] Backend is running on port 8000
- [ ] Profile is saved (blood group shows on dashboard)
- [ ] QR code is visible on dashboard
- [ ] Opening `http://localhost:8000/emergency/<your-profile-id>` works
- [ ] You see your name and info on the emergency card

---

## 🔗 ACCESSING FROM PHONE:

### If you want phone to access QR code:

**Problem:** Phone can't access `localhost:8000`

**Solution:** Use your computer's IP address

### Step 1: Find Computer IP
```bash
# Windows:
ipconfig
# Look for IPv4 Address (e.g., 192.168.1.5)

# Mac/Linux:
ifconfig
# Look for inet address
```

### Step 2: Update Backend URL
Edit `backend/main.py` line 316:
```python
# Change from:
qr_url = f"http://localhost:8000/emergency/{profile.id}"

# To:
qr_url = f"http://192.168.1.5:8000/emergency/{profile.id}"
```

### Step 3: Allow External Access
Run backend as:
```bash
python main.py --host 0.0.0.0
```

### Step 4: Regenerate Profile
- Go to Profile
- Click "Save Profile" again
- New QR code with correct IP

Now phone can scan and access!

---

## 🆘 STILL NOT WORKING?

### Last Resort - Complete Fresh Start:

1. **Stop everything**
   - Run `STOP_SERVERS.bat`
   - Close all browsers

2. **Delete database**
   ```
   del backend\emergency_card.db
   ```

3. **Clear browser cache**
   - Ctrl+Shift+Delete
   - Clear everything

4. **Start fresh**
   - Run `START_CLEAN.bat`
   - Register NEW account (different email)
   - Create profile
   - Test QR code

5. **Check backend logs**
   - Look for profile ID when saving
   - Should be a long UUID string
   - Copy it and test manually:
     `http://localhost:8000/emergency/<that-id>`

---

**If QR still doesn't work after this, there's a code bug. Check backend console for error messages!**
