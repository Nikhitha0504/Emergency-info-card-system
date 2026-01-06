from fastapi import FastAPI, HTTPException, Depends, status, File, UploadFile, Form
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse, FileResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from sqlalchemy import create_engine, Column, String, Integer, Boolean, DateTime, Text, ForeignKey
from sqlalchemy.orm import sessionmaker, Session, relationship, declarative_base
from passlib.context import CryptContext
from jose import JWTError, jwt
from datetime import datetime, timedelta
import qrcode
from io import BytesIO
import base64
from pydantic import BaseModel, EmailStr
from typing import Optional, List
import uuid
import os
from pathlib import Path

# Configuration
SECRET_KEY = "your-secret-key-change-in-production"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

# Database setup
SQLALCHEMY_DATABASE_URL = "sqlite:///./emergency_card.db"
engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# Password hashing
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# Database Models
class User(Base):
    __tablename__ = "users"
    
    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    email = Column(String, unique=True, index=True, nullable=False)
    password_hash = Column(String, nullable=False)
    full_name = Column(String, nullable=False)
    phone = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    profile = relationship("EmergencyProfile", back_populates="user", uselist=False)

class EmergencyProfile(Base):
    __tablename__ = "emergency_profiles"
    
    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    user_id = Column(String, ForeignKey("users.id"), unique=True)
    
    # Personal Info
    age = Column(Integer)
    gender = Column(String)
    blood_group = Column(String)
    height = Column(String)
    weight = Column(String)
    address = Column(Text)
    
    # Medical Info
    medical_conditions = Column(Text)
    allergies = Column(Text)
    medications = Column(Text)
    medical_notes = Column(Text)
    
    # Emergency
    qr_code_data = Column(Text)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    user = relationship("User", back_populates="profile")
    contacts = relationship("EmergencyContact", back_populates="profile", cascade="all, delete-orphan")

class EmergencyContact(Base):
    __tablename__ = "emergency_contacts"
    
    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    profile_id = Column(String, ForeignKey("emergency_profiles.id"))
    
    name = Column(String, nullable=False)
    relation = Column(String)
    phone = Column(String, nullable=False)
    email = Column(String)
    priority = Column(Integer, default=1)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    profile = relationship("EmergencyProfile", back_populates="contacts")

class AccessLog(Base):
    __tablename__ = "access_logs"
    
    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    profile_id = Column(String)
    accessed_by = Column(String)
    access_type = Column(String)
    ip_address = Column(String)
    location = Column(String)
    timestamp = Column(DateTime, default=datetime.utcnow)

# Create tables
Base.metadata.create_all(bind=engine)

# Pydantic Models
class UserRegister(BaseModel):
    email: EmailStr
    password: str
    full_name: str
    phone: Optional[str] = None

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class Token(BaseModel):
    access_token: str
    token_type: str

class ProfileCreate(BaseModel):
    age: Optional[int] = None
    gender: Optional[str] = None
    blood_group: Optional[str] = None
    height: Optional[str] = None
    weight: Optional[str] = None
    address: Optional[str] = None
    medical_conditions: Optional[str] = None
    allergies: Optional[str] = None
    medications: Optional[str] = None
    medical_notes: Optional[str] = None

class ContactCreate(BaseModel):
    name: str
    relation: str
    phone: str
    email: Optional[str] = None
    priority: Optional[int] = 1

# FastAPI app
app = FastAPI(title="Emergency Card System", version="1.0")

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Utility functions
def verify_password(plain_password, hashed_password):
    return pwd_context.verify(plain_password, hashed_password)

def get_password_hash(password):
    return pwd_context.hash(password)

def create_access_token(data: dict):
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt

def get_current_user(token: str, db: Session = Depends(get_db)):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        email: str = payload.get("sub")
        if email is None:
            raise HTTPException(status_code=401, detail="Invalid token")
    except JWTError:
        raise HTTPException(status_code=401, detail="Invalid token")
    
    user = db.query(User).filter(User.email == email).first()
    if user is None:
        raise HTTPException(status_code=401, detail="User not found")
    return user

def generate_qr_code(data: str):
    qr = qrcode.QRCode(version=1, box_size=10, border=5)
    qr.add_data(data)
    qr.make(fit=True)
    img = qr.make_image(fill_color="black", back_color="white")
    
    buffered = BytesIO()
    img.save(buffered, format="PNG")
    img_str = base64.b64encode(buffered.getvalue()).decode()
    return f"data:image/png;base64,{img_str}"

# Routes

# Health check
@app.get("/")
async def root():
    return {"message": "Emergency Card API is running", "status": "healthy"}

# Authentication
@app.post("/api/auth/register", response_model=Token)
async def register(user_data: UserRegister, db: Session = Depends(get_db)):
    # Check if user exists
    existing_user = db.query(User).filter(User.email == user_data.email).first()
    if existing_user:
        raise HTTPException(status_code=400, detail="Email already registered")
    
    # Create new user
    new_user = User(
        email=user_data.email,
        password_hash=get_password_hash(user_data.password),
        full_name=user_data.full_name,
        phone=user_data.phone
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    
    # Create access token
    access_token = create_access_token(data={"sub": new_user.email})
    return {"access_token": access_token, "token_type": "bearer"}

@app.post("/api/auth/login", response_model=Token)
async def login(user_data: UserLogin, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.email == user_data.email).first()
    if not user or not verify_password(user_data.password, user.password_hash):
        raise HTTPException(status_code=401, detail="Invalid email or password")
    
    access_token = create_access_token(data={"sub": user.email})
    return {"access_token": access_token, "token_type": "bearer"}

# User Profile
@app.get("/api/user/me")
async def get_current_user_info(token: str, db: Session = Depends(get_db)):
    user = get_current_user(token, db)
    return {
        "id": user.id,
        "email": user.email,
        "full_name": user.full_name,
        "phone": user.phone,
        "created_at": user.created_at
    }

# Emergency Profile
@app.get("/api/profile")
async def get_user_profile(token: str, db: Session = Depends(get_db)):
    user = get_current_user(token, db)
    profile = db.query(EmergencyProfile).filter(EmergencyProfile.user_id == user.id).first()
    
    if not profile:
        return {
            "profile": None,
            "user": {
                "id": user.id,
                "email": user.email,
                "full_name": user.full_name,
                "phone": user.phone
            }
        }
    
    return {
        "profile": {
            "id": profile.id,
            "age": profile.age,
            "gender": profile.gender,
            "blood_group": profile.blood_group,
            "height": profile.height,
            "weight": profile.weight,
            "address": profile.address,
            "medical_conditions": profile.medical_conditions,
            "allergies": profile.allergies,
            "medications": profile.medications,
            "medical_notes": profile.medical_notes,
            "qr_code_data": profile.qr_code_data,
            "is_active": profile.is_active,
            "created_at": profile.created_at,
            "updated_at": profile.updated_at
        },
        "user": {
            "id": user.id,
            "email": user.email,
            "full_name": user.full_name,
            "phone": user.phone
        }
    }

@app.post("/api/profile")
async def create_or_update_profile(
    profile_data: ProfileCreate,
    token: str,
    db: Session = Depends(get_db)
):
    user = get_current_user(token, db)
    
    # Check if profile exists
    profile = db.query(EmergencyProfile).filter(EmergencyProfile.user_id == user.id).first()
    
    if profile:
        # Update existing profile
        for key, value in profile_data.dict(exclude_unset=True).items():
            setattr(profile, key, value)
        profile.updated_at = datetime.utcnow()
        
        # Regenerate QR code with existing profile ID
        qr_url = f"http://localhost:8000/emergency/{profile.id}"
        profile.qr_code_data = generate_qr_code(qr_url)
        
        db.commit()
        db.refresh(profile)
    else:
        # Create new profile WITHOUT QR code first
        profile = EmergencyProfile(
            user_id=user.id,
            **profile_data.dict(exclude_unset=True)
        )
        db.add(profile)
        db.commit()  # Commit to get the profile ID
        db.refresh(profile)  # Refresh to get the generated ID
        
        # NOW generate QR code with the actual profile ID
        qr_url = f"http://localhost:8000/emergency/{profile.id}"
        profile.qr_code_data = generate_qr_code(qr_url)
        
        db.commit()  # Commit again to save the QR code
        db.refresh(profile)
    
    return {
        "message": "Profile saved successfully",
        "profile_id": profile.id,
        "qr_code_data": profile.qr_code_data
    }

@app.get("/api/profile/{profile_id}")
async def get_profile_by_id(profile_id: str, db: Session = Depends(get_db)):
    profile = db.query(EmergencyProfile).filter(EmergencyProfile.id == profile_id).first()
    
    if not profile:
        raise HTTPException(status_code=404, detail="Profile not found")
    
    user = db.query(User).filter(User.id == profile.user_id).first()
    
    return {
        "id": profile.id,
        "user_name": user.full_name if user else "Unknown",
        "age": profile.age,
        "gender": profile.gender,
        "blood_group": profile.blood_group,
        "height": profile.height,
        "weight": profile.weight,
        "address": profile.address,
        "medical_conditions": profile.medical_conditions,
        "allergies": profile.allergies,
        "medications": profile.medications,
        "medical_notes": profile.medical_notes,
        "qr_code_data": profile.qr_code_data,
        "is_active": profile.is_active,
        "created_at": profile.created_at,
        "updated_at": profile.updated_at
    }

# Emergency Contacts
@app.post("/api/contacts")
async def add_contact(
    contact_data: ContactCreate,
    token: str,
    db: Session = Depends(get_db)
):
    user = get_current_user(token, db)
    profile = db.query(EmergencyProfile).filter(EmergencyProfile.user_id == user.id).first()
    
    if not profile:
        raise HTTPException(status_code=404, detail="Please create emergency profile first")
    
    contact = EmergencyContact(
        profile_id=profile.id,
        **contact_data.dict()
    )
    db.add(contact)
    db.commit()
    db.refresh(contact)
    
    return {"message": "Contact added successfully", "contact_id": contact.id}

@app.get("/api/contacts")
async def get_contacts(token: str, db: Session = Depends(get_db)):
    user = get_current_user(token, db)
    profile = db.query(EmergencyProfile).filter(EmergencyProfile.user_id == user.id).first()
    
    if not profile:
        return {"contacts": []}
    
    contacts = db.query(EmergencyContact).filter(
        EmergencyContact.profile_id == profile.id
    ).order_by(EmergencyContact.priority).all()
    
    return {
        "contacts": [
            {
                "id": c.id,
                "name": c.name,
                "relation": c.relation,
                "phone": c.phone,
                "email": c.email,
                "priority": c.priority
            }
            for c in contacts
        ]
    }

@app.delete("/api/contacts/{contact_id}")
async def delete_contact(contact_id: str, token: str, db: Session = Depends(get_db)):
    user = get_current_user(token, db)
    profile = db.query(EmergencyProfile).filter(EmergencyProfile.user_id == user.id).first()
    
    if not profile:
        raise HTTPException(status_code=404, detail="Profile not found")
    
    contact = db.query(EmergencyContact).filter(
        EmergencyContact.id == contact_id,
        EmergencyContact.profile_id == profile.id
    ).first()
    
    if not contact:
        raise HTTPException(status_code=404, detail="Contact not found")
    
    db.delete(contact)
    db.commit()
    
    return {"message": "Contact deleted successfully"}

# Public Emergency Access
@app.get("/emergency/{profile_id}", response_class=HTMLResponse)
async def view_emergency_card(profile_id: str, db: Session = Depends(get_db)):
    print(f"🔍 Looking for profile ID: {profile_id}")
    profile = db.query(EmergencyProfile).filter(EmergencyProfile.id == profile_id).first()
    
    if not profile:
        print(f"❌ Profile not found: {profile_id}")
        return """
        <html>
        <head>
            <title>Profile Not Found</title>
            <style>
                body { font-family: Arial; text-align: center; padding: 50px; }
                h1 { color: #e74c3c; }
            </style>
        </head>
        <body>
            <h1>❌ Emergency Card Not Found</h1>
            <p>Profile ID: {}</p>
            <p>This emergency card does not exist or has been deleted.</p>
        </body>
        </html>
        """.format(profile_id)
    
    if not profile.is_active:
        print(f"⚠️ Profile inactive: {profile_id}")
        return "<h1>Emergency card is inactive</h1>"
    
    print(f"✅ Profile found: {profile_id}")
    user = profile.user
    contacts = db.query(EmergencyContact).filter(
        EmergencyContact.profile_id == profile_id
    ).order_by(EmergencyContact.priority).all()
    
    # Log access
    log = AccessLog(
        profile_id=profile_id,
        accessed_by="Emergency Responder",
        access_type="QR_SCAN",
        ip_address="Unknown",
        location="Unknown"
    )
    db.add(log)
    db.commit()
    
    # Generate HTML
    html_content = f"""
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Emergency Medical Info Card - {user.full_name}</title>

        <style>
            * {{
                margin: 0;
                padding: 0;
                box-sizing: border-box;
            }}

            body {{
                font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                background: #f2f2f2;
                min-height: 100vh;
                display: flex;
                justify-content: center;
                align-items: center;
                padding: 20px;
            }}

            .emergency-card {{
                width: 100%;
                max-width: 400px;
                background: #ffffff;
                border-radius: 14px;
                overflow: hidden;
                box-shadow: 0 15px 40px rgba(0, 0, 0, 0.25);
            }}

            .card-header {{
                background: linear-gradient(135deg, #ff3b3b 0%, #ff1f1f 100%);
                padding: 26px 18px;
                text-align: center;
                color: white;
            }}

            .card-header h1 {{
                font-size: 22px;
                font-weight: 800;
                letter-spacing: 0.8px;
                margin-bottom: 6px;
            }}

            .card-header p {{
                font-size: 13px;
                opacity: 0.95;
            }}

            .card-body {{
                padding: 22px;
            }}

            .section {{
                margin-bottom: 18px;
            }}

            .section-title {{
                font-size: 15px;
                font-weight: 800;
                color: #000000;
                margin-bottom: 8px;
            }}

            .detail-item {{
                background: #f3f3f3;
                border-radius: 6px;
                padding: 8px 10px;
                margin-bottom: 6px;
                font-size: 14px;
                color: #222;
            }}

            .detail-label {{
                font-weight: 700;
                color: #000;
            }}

            .blood-group-wrapper {{
                display: flex;
                justify-content: center;
                margin-top: 6px;
            }}

            .blood-group-badge {{
                background: #e11d48;
                color: white;
                padding: 10px 34px;
                border-radius: 30px;
                font-size: 22px;
                font-weight: 800;
                letter-spacing: 1px;
                box-shadow: 0 4px 14px rgba(225, 29, 72, 0.4);
            }}

            .info-text {{
                background: #f7f7f7;
                border-radius: 6px;
                padding: 8px 10px;
                font-size: 14px;
                color: #222;
                line-height: 1.5;
            }}

            .emergency-contacts {{
                margin-top: 22px;
                padding-top: 18px;
                border-top: 2px solid #eee;
            }}

            .contact-card {{
                margin-bottom: 20px;
            }}

            .contact-card:last-child {{
                margin-bottom: 0;
            }}

            .contact-name {{
                font-size: 15px;
                font-weight: 700;
                color: #000;
                margin-bottom: 12px;
            }}

            .contact-relation {{
                font-size: 13px;
                color: #555;
                font-weight: 500;
            }}

            .action-buttons {{
                display: flex;
                flex-direction: column;
                gap: 10px;
            }}

            .btn {{
                padding: 14px;
                border-radius: 8px;
                font-size: 15px;
                font-weight: 700;
                text-align: center;
                text-decoration: none;
                color: white;
                transition: 0.25s ease;
            }}

            .btn-call {{
                background: #16a34a;
            }}

            .btn-sms {{
                background: #f59e0b;
            }}

            .btn-whatsapp {{
                background: #22c55e;
            }}

            .btn:hover {{
                opacity: 0.92;
                transform: translateY(-1px);
            }}

            @media (max-width: 480px) {{
                .card-header h1 {{
                    font-size: 20px;
                }}

                .card-body {{
                    padding: 18px;
                }}
            }}
        </style>
    </head>

    <body>

    <div class="emergency-card">

        <div class="card-header">
            <h1>EMERGENCY MEDICAL INFO</h1>
            <p>For First Responders</p>
        </div>

        <div class="card-body">

            <div class="section">
                <div class="section-title">Personal Details</div>
                <div class="detail-item"><span class="detail-label">Name:</span> {user.full_name}</div>
                <div class="detail-item"><span class="detail-label">Age:</span> {profile.age or 'Not specified'}</div>
                {f'<div class="detail-item"><span class="detail-label">Gender:</span> {profile.gender}</div>' if profile.gender else ''}
            </div>

            <div class="section">
                <div class="section-title">Blood Group</div>
                <div class="blood-group-wrapper">
                    <div class="blood-group-badge">{profile.blood_group or 'Unknown'}</div>
                </div>
            </div>

            {f'''
            <div class="section">
                <div class="section-title">Allergies</div>
                <div class="info-text">{', '.join([allergy.strip() for allergy in profile.allergies.split(',') if allergy.strip()])}</div>
            </div>
            ''' if profile.allergies else ''}

            {f'''
            <div class="section">
                <div class="section-title">Medical Conditions</div>
                <div class="info-text">{profile.medical_conditions}</div>
            </div>
            ''' if profile.medical_conditions else ''}

            {f'''
            <div class="section">
                <div class="section-title">Medications</div>
                <div class="info-text">{profile.medications}</div>
            </div>
            ''' if profile.medications else ''}

            <div class="emergency-contacts">
                <div class="section-title">Emergency Contacts</div>

                {chr(10).join([f'''
                <div class="contact-card">
                    <div class="contact-name">
                        {c.name} <span class="contact-relation">({c.relation})</span>
                    </div>

                    <div class="action-buttons">
                        <a href="tel:{c.phone}" class="btn btn-call">Call {c.phone}</a>
                        <a href="sms:{c.phone}?body=Emergency! I need help." class="btn btn-sms">
                            Send Emergency SMS
                        </a>
                        <a href="https://wa.me/{c.phone.replace('+', '').replace(' ', '')}?text=Emergency! I need help."
                           class="btn btn-whatsapp">
                            WhatsApp Emergency
                        </a>
                    </div>
                </div>
                ''' for c in contacts])}

            </div>

        </div>
    </div>

    </body>
    </html>
    """
    
    return html_content

# Access Logs
@app.get("/api/logs")
async def get_access_logs(token: str, db: Session = Depends(get_db)):
    user = get_current_user(token, db)
    profile = db.query(EmergencyProfile).filter(EmergencyProfile.user_id == user.id).first()
    
    if not profile:
        return {"logs": []}
    
    logs = db.query(AccessLog).filter(
        AccessLog.profile_id == profile.id
    ).order_by(AccessLog.timestamp.desc()).limit(50).all()
    
    return {
        "logs": [
            {
                "id": log.id,
                "accessed_by": log.accessed_by,
                "access_type": log.access_type,
                "timestamp": log.timestamp
            }
            for log in logs
        ]
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
