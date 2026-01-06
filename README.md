
# 🚨 Emergency info Card System - Complete Application

A life-saving emergency medical information system with user-friendly forms to enter all details.

## ✨ Features

### User Features:
- 📝 **Easy Registration & Login** - Simple forms, no JSON required
- 👤 **Complete Profile Management** - Age, blood group, medical info
- 💊 **Medical Information** - Allergies, conditions, medications
- 📞 **Emergency Contacts** - Add multiple contacts with priority
- 🔍 **QR Code Generation** - Automatic QR code for instant access
- 📊 **Access Logs** - Track when your card was scanned
- 📱 **Mobile Responsive** - Works perfectly on phones

### Emergency Access:
- ⚡ **Instant Information** - Scan QR to view medical details
- 🏥 **First Responder Friendly** - Clear, organized display
- 📞 **One-Click Actions** - Call, SMS, WhatsApp emergency contacts
- 🔒 **Privacy Protected** - No login required for emergency view

## 🚀 How to Run (Complete Setup)

### Prerequisites:
- Python 3.8 or higher
- Modern web browser (Chrome, Firefox, Safari, Edge)

### Step-by-Step Setup:

#### 1. Extract the ZIP file
```bash
# Extract emergency_card_app.zip to any folder
```

#### 2. Install Backend Dependencies
```bash
# Open terminal/command prompt in the project folder
cd emergency_card_app/backend

# Install required packages
pip install -r requirements.txt
```

#### 3. Start Backend Server
```bash
# Still in backend folder
python main.py
```

The backend will start on: `http://localhost:8000`

#### 4. Open Frontend (In Another Terminal)
```bash
# Open new terminal in project folder
cd emergency_card_app/frontend

# For Windows - using Python's built-in server:
python -m http.server 3000

# For Mac/Linux:
python3 -m http.server 3000
```

The frontend will start on: `http://localhost:3000`

#### 5. Access the Application
Open your browser and go to: **http://localhost:3000**

## 📱 How to Use the App

### For New Users:

1. **Register Account**
   - Click "Register here" link
   - Enter your full name, email, phone, password
   - Click "Create Account"
   - You'll be automatically logged in

2. **Create Emergency Profile**
   - Click "Profile" in navigation
   - Fill in personal information:
     - Age, Gender, Height, Weight
     - Blood Group (Required!)
   - Fill in medical information:
     - Allergies (very important!)
     - Medical conditions
     - Current medications
   - Click "Save Profile & Generate QR"

3. **Add Emergency Contacts**
   - Click "Contacts" in navigation
   - Enter contact details:
     - Name (e.g., "Sita Devi")
     - Relationship (e.g., "Mother")
     - Phone number
     - Email (optional)
     - Priority (1 = highest)
   - Click "Add Contact"
   - Add multiple contacts

4. **Download Your QR Code**
   - Go to "Dashboard"
   - Your QR code will be displayed
   - Click "Download QR Code"
   - Print it or keep it on your phone lock screen

### For Emergency Access:

1. **Scan the QR Code**
   - Any phone camera can scan it
   - No app installation needed
   - Works even if phone is locked

2. **View Emergency Information**
   - Opens directly in browser
   - Shows: Name, Blood Group, Allergies, Conditions, Medications
   - Lists all emergency contacts

3. **Contact Emergency Contacts**
   - Click "Call" button to directly call
   - Click "Send Emergency SMS" to text
   - Click "WhatsApp Emergency" to message

## 📂 Project Structure

```
emergency_card_app/
├── backend/
│   ├── main.py              # FastAPI server with all endpoints
│   ├── requirements.txt     # Python dependencies
│   └── emergency_card.db    # SQLite database (auto-created)
├── frontend/
│   ├── index.html          # Main HTML page with forms
│   └── static/
│       ├── css/
│       │   └── style.css   # Complete styling
│       └── js/
│           └── app.js      # JavaScript logic
└── README.md               # This file
```

## 🔧 API Endpoints

### Authentication:
- `POST /api/auth/register` - Create new account
- `POST /api/auth/login` - User login
- `GET /api/user/me` - Get current user info

### Profile Management:
- `POST /api/profile` - Create/Update emergency profile
- `GET /api/profile` - Get user's profile

### Emergency Contacts:
- `POST /api/contacts` - Add emergency contact
- `GET /api/contacts` - List all contacts
- `DELETE /api/contacts/{id}` - Delete contact

### Public Access:
- `GET /emergency/{profile_id}` - View emergency card (no auth)

### Logs:
- `GET /api/logs` - Get access logs

## 🎨 UI Features

- ✅ Clean, modern design
- ✅ Mobile responsive
- ✅ Form validation
- ✅ Real-time updates
- ✅ Toast notifications
- ✅ Loading indicators
- ✅ Beautiful gradients
- ✅ Easy navigation

## 🔒 Security Features

- 🔐 Password hashing (bcrypt)
- 🎫 JWT token authentication
- 🔒 Secure sessions
- 📝 Access logging
- 🛡️ Input validation
- 🔏 HTTPS ready

## 📱 Mobile Features

- Works on all screen sizes
- Touch-friendly buttons
- Optimized forms
- Fast loading
- Offline QR code viewing

## 🌟 Data You Can Enter

### Personal Info:
- Age, Gender
- Height, Weight
- Blood Group (A+, A-, B+, B-, AB+, AB-, O+, O-)
- Address

### Medical Info:
- Allergies (e.g., "Penicillin, Peanuts, Latex")
- Medical Conditions (e.g., "Asthma, Diabetes")
- Current Medications (e.g., "Salbutamol inhaler - 2 puffs")
- Additional medical notes

### Emergency Contacts:
- Name
- Relationship (Mother, Father, Spouse, Friend, Doctor)
- Phone number (with country code)
- Email address
- Priority level (1-4)

## 🔧 Troubleshooting

### Backend not starting?
```bash
# Install dependencies again
pip install --upgrade -r requirements.txt
```

### Frontend not loading?
```bash
# Try a different port
python -m http.server 8080
# Then open http://localhost:8080
```

### Database issues?
```bash
# Delete the database file and restart
rm emergency_card.db
python main.py
```

### CORS errors?
Make sure both backend (8000) and frontend (3000) are running on the correct ports.

## 🎯 Use Cases

1. **Medical Emergencies** - Instant access to critical info
2. **Accidents** - First responders can see blood type, allergies
3. **Unconscious Patients** - No need to unlock phone
4. **Travel** - Keep emergency card in wallet
5. **Elderly Care** - Easy access to medical history
6. **Sports/Adventure** - For outdoor activities
7. **Chronic Conditions** - Quick reference for conditions

## 📞 Emergency Card Display Features

When someone scans your QR code, they see:

✅ Full name and age
✅ Blood group (large, prominent)
✅ Allergies (with warning symbol)
✅ Medical conditions
✅ Current medications
✅ Emergency contacts with:
   - One-click call button
   - SMS button
   - WhatsApp button
✅ Automatic access logging
✅ Owner notification

## 💡 Tips for Best Results

1. **Keep Information Updated** - Update profile regularly
2. **Add Multiple Contacts** - At least 2-3 emergency contacts
3. **Print QR Code** - Keep physical copy in wallet
4. **Phone Lock Screen** - Set QR as lock screen wallpaper
5. **Share with Family** - Let family know about your emergency card
6. **Test Regularly** - Scan your QR to verify it works
7. **Update Medications** - Keep medication list current

## 🌐 Deployment Options

### For Production:
- Backend: Deploy to Heroku, Render, Railway, or AWS
- Frontend: Deploy to Vercel, Netlify, or GitHub Pages
- Database: Upgrade to PostgreSQL for production

### Environment Variables:
```
SECRET_KEY=your-super-secret-key-change-this
DATABASE_URL=postgresql://...
```

## 📄 License

MIT License - Free to use for personal and commercial projects

## 👨‍💻 Developer

Created for final year project demonstration
Complete system with user-friendly forms - no JSON knowledge required!

## 📝 Notes

- All data is stored locally in SQLite database
- No external API calls required
- Can work offline after initial load
- QR codes are generated automatically
- Emergency page works without authentication

---

## Telugu Instructions (తెలుగు సూచనలు)

### యాప్ ఎలా వాడాలి:

1. **కొత్త ఖాతా సృష్టించండి**
   - "Register here" లింక్ క్లిక్ చేయండి
   - పేరు, ఈమెయిల్, ఫోన్, పాస్వర్డ్ ఎంటర్ చేయండి
   - "Create Account" క్లిక్ చేయండి

2. **ప్రొఫైల్ పూరించండి**
   - "Profile" మెను క్లిక్ చేయండి
   - వ్యక్తిగత సమాచారం ఎంటర్ చేయండి
   - వైద్య సమాచారం ఎంటర్ చేయండి (అలర్జీలు చాలా ముఖ్యం!)
   - "Save Profile" క్లిక్ చేయండి

3. **ఎమర్జెన్సీ కాంటాక్ట్స్ జోడించండి**
   - "Contacts" మెను క్లిక్ చేయండి
   - పేరు, సంబంధం, ఫోన్ నెంబర్ ఎంటర్ చేయండి
   - "Add Contact" క్లిక్ చేయండి

4. **QR కోడ్ డౌన్లోడ్ చేయండి**
   - "Dashboard" కు వెళ్ళండి
   - QR కోడ్ చూడగలరు
   - "Download QR Code" క్లిక్ చేసి సేవ్ చేయండి

### ఎమర్జెన్సీలో:
- QR కోడ్ స్కాన్ చేయండి
- వైద్య సమాచారం వెంటనే కనిపిస్తుంది
- కాల్ బటన్ క్లిక్ చేసి ఎమర్జెన్సీ కాంటాక్ట్ కు కాల్ చేయవచ్చు

---

**🚑 Stay Safe! Keep Your Emergency Card Ready! 🚑**

