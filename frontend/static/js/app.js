// Configuration
const API_URL = 'http://localhost:8000';
let authToken = localStorage.getItem('authToken');
let currentUser = null;

// Initialize app
document.addEventListener('DOMContentLoaded', () => {
    if (authToken) {
        loadUserData();
    }
});

// Show/Hide Loading
function showLoading() {
    document.getElementById('loadingOverlay').style.display = 'flex';
}

function hideLoading() {
    document.getElementById('loadingOverlay').style.display = 'none';
}

// Show Toast
function showToast(message, type = 'success') {
    const toast = document.getElementById('toast');
    toast.textContent = message;
    toast.className = `toast ${type} show`;
    
    setTimeout(() => {
        toast.classList.remove('show');
    }, 3000);
}

// Toggle Auth Forms
function toggleAuthForm() {
    const loginForm = document.getElementById('loginForm');
    const registerForm = document.getElementById('registerForm');
    
    if (loginForm.style.display === 'none') {
        loginForm.style.display = 'block';
        registerForm.style.display = 'none';
    } else {
        loginForm.style.display = 'none';
        registerForm.style.display = 'block';
    }
}

// Handle Login
async function handleLogin(event) {
    event.preventDefault();
    showLoading();
    
    const email = document.getElementById('loginEmail').value;
    const password = document.getElementById('loginPassword').value;
    
    try {
        const response = await fetch(`${API_URL}/api/auth/login`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ email, password })
        });
        
        const data = await response.json();
        
        if (response.ok) {
            authToken = data.access_token;
            localStorage.setItem('authToken', authToken);
            showToast('Login successful!', 'success');
            await loadUserData();
        } else {
            showToast(data.detail || 'Login failed', 'error');
        }
    } catch (error) {
        showToast('Network error. Please try again.', 'error');
    } finally {
        hideLoading();
    }
}

// Handle Register
async function handleRegister(event) {
    event.preventDefault();
    console.log('📝 Registration started...');
    showLoading();
    
    const full_name = document.getElementById('regName').value;
    const email = document.getElementById('regEmail').value;
    const phone = document.getElementById('regPhone').value;
    const password = document.getElementById('regPassword').value;
    
    console.log('📤 Sending registration data:', { email, full_name, phone });
    
    try {
        const response = await fetch(`${API_URL}/api/auth/register`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ email, password, full_name, phone })
        });
        
        console.log('📥 Registration response status:', response.status);
        const data = await response.json();
        console.log('📥 Registration response data:', data);
        
        if (response.ok) {
            authToken = data.access_token;
            localStorage.setItem('authToken', authToken);
            console.log('✅ Registration successful! Token saved.');
            showToast('Account created successfully!', 'success');
            console.log('🔄 Loading user data after registration...');
            await loadUserData();
        } else {
            console.error('❌ Registration failed:', data.detail);
            showToast(data.detail || 'Registration failed', 'error');
        }
    } catch (error) {
        console.error('❌ Network error during registration:', error);
        showToast('Network error. Please try again.', 'error');
    } finally {
        hideLoading();
    }
}

// Load User Data
async function loadUserData() {
    console.log('🔄 Loading user data...');
    try {
        // Get user info
        console.log('📡 Fetching user info from:', `${API_URL}/api/user/me`);
        const userResponse = await fetch(`${API_URL}/api/user/me?token=${authToken}`);
        console.log('📥 User response status:', userResponse.status);
        
        if (!userResponse.ok) {
            console.error('❌ User response not OK, logging out');
            logout();
            return;
        }
        currentUser = await userResponse.json();
        console.log('✅ User loaded:', currentUser);
        
        // Check if DOM elements exist
        const authSection = document.getElementById('authSection');
        const appSection = document.getElementById('appSection');
        const navbar = document.getElementById('navbar');
        const userNameDisplay = document.getElementById('userNameDisplay');
        
        if (!authSection || !appSection || !navbar || !userNameDisplay) {
            console.error('❌ CRITICAL: Required DOM elements not found!');
            console.error('This usually means you are running the server from the wrong directory.');
            console.error('Make sure to run: python -m http.server 3000 FROM THE FRONTEND FOLDER');
            showToast('ERROR: App not loaded correctly. Check console (F12)', 'error');
            return;
        }
        
        // Show app section
        authSection.style.display = 'none';
        appSection.style.display = 'block';
        navbar.style.display = 'block';
        
        // Update dashboard
        userNameDisplay.textContent = currentUser.full_name;
        console.log('👤 User name displayed:', currentUser.full_name);
        
        // Load profile
        console.log('📋 Loading profile...');
        await loadProfile();
        console.log('📞 Loading contacts...');
        await loadContacts();
        console.log('📊 Loading logs...');
        await loadLogs();
        
        console.log('✅ All data loaded successfully!');
        showSection('dashboard');
    } catch (error) {
        console.error('❌ Error loading user data:', error);
        console.error('Stack trace:', error.stack);
        showToast('Error loading app. Check console (F12) for details.', 'error');
        logout();
    }
}

// Load Profile
async function loadProfile() {
    try {
        console.log('📋 Loading profile...');
        const response = await fetch(`${API_URL}/api/profile?token=${authToken}`);
        
        if (response.ok) {
            const data = await response.json();
            console.log('📥 Profile data received:', data);
            const profile = data.profile; // Get nested profile object
            
            // Safely update dashboard
            const bloodGroupDisplay = document.getElementById('bloodGroupDisplay');
            if (bloodGroupDisplay) {
                bloodGroupDisplay.textContent = profile?.blood_group || '-';
            }
            
            if (profile) {
                console.log('✅ Profile exists, filling form...');
                
                // Show QR code
                if (profile.qr_code_data) {
                    const qrSection = document.getElementById('qrSection');
                    const qrCodeImage = document.getElementById('qrCodeImage');
                    if (qrSection && qrCodeImage) {
                        qrSection.style.display = 'block';
                        qrCodeImage.src = profile.qr_code_data;
                    }
                }
                
                // Safely fill form fields
                const fields = {
                    'age': profile.age || '',
                    'gender': profile.gender || '',
                    'bloodGroup': profile.blood_group || '',
                    'height': profile.height || '',
                    'weight': profile.weight || '',
                    'address': profile.address || '',
                    'allergies': profile.allergies || '',
                    'medicalConditions': profile.medical_conditions || '',
                    'medications': profile.medications || '',
                    'medicalNotes': profile.medical_notes || ''
                };
                
                for (const [id, value] of Object.entries(fields)) {
                    const element = document.getElementById(id);
                    if (element) {
                        element.value = value;
                    }
                }
            } else {
                console.log('ℹ️ No profile yet - showing empty form');
            }
        }
        console.log('✅ Profile loaded successfully');
    } catch (error) {
        console.error('❌ Error loading profile:', error);
    }
}

// Handle Profile Submit
async function handleProfileSubmit(event) {
    event.preventDefault();
    showLoading();
    
    const profileData = {
        age: parseInt(document.getElementById('age').value) || null,
        gender: document.getElementById('gender').value || null,
        blood_group: document.getElementById('bloodGroup').value,
        height: document.getElementById('height').value || null,
        weight: document.getElementById('weight').value || null,
        address: document.getElementById('address').value || null,
        allergies: document.getElementById('allergies').value || null,
        medical_conditions: document.getElementById('medicalConditions').value || null,
        medications: document.getElementById('medications').value || null,
        medical_notes: document.getElementById('medicalNotes').value || null
    };
    
    try {
        const response = await fetch(`${API_URL}/api/profile?token=${authToken}`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(profileData)
        });
        
        const data = await response.json();
        
        if (response.ok) {
            showToast('Profile saved successfully!', 'success');
            
            // Update QR code
            if (data.qr_code_data) {
                document.getElementById('qrSection').style.display = 'block';
                document.getElementById('qrCodeImage').src = data.qr_code_data;
                document.getElementById('bloodGroupDisplay').textContent = profileData.blood_group;
            }
            
            // Switch to dashboard
            setTimeout(() => showSection('dashboard'), 1000);
        } else {
            showToast(data.detail || 'Failed to save profile', 'error');
        }
    } catch (error) {
        showToast('Network error. Please try again.', 'error');
    } finally {
        hideLoading();
    }
}

// Load Contacts
async function loadContacts() {
    try {
        console.log('📞 Loading contacts...');
        const response = await fetch(`${API_URL}/api/contacts?token=${authToken}`);
        
        if (response.ok) {
            const data = await response.json();
            const contacts = data.contacts || [];
            console.log('📥 Contacts loaded:', contacts.length);
            
            // Update dashboard count
            const contactCountDisplay = document.getElementById('contactCountDisplay');
            if (contactCountDisplay) {
                contactCountDisplay.textContent = contacts.length;
            }
            
            // Display contacts
            const contactsList = document.getElementById('contactsList');
            if (!contactsList) {
                console.warn('⚠️ contactsList element not found');
                return;
            }
            
            if (contacts.length === 0) {
                contactsList.innerHTML = `
                    <div class="empty-state">
                        <div class="empty-state-icon">📞</div>
                        <div class="empty-state-text">No emergency contacts yet</div>
                        <div class="empty-state-subtext">Add contacts who should be notified in emergencies</div>
                    </div>
                `;
            } else {
                contactsList.innerHTML = contacts.map(contact => `
                    <div class="contact-card">
                        <div class="contact-header">
                            <div>
                                <div class="contact-name">${contact.name}</div>
                                <div class="contact-relation">${contact.relation}</div>
                            </div>
                            <button onclick="deleteContact('${contact.id}')" class="btn btn-danger">Delete</button>
                        </div>
                        <div class="contact-info">📱 ${contact.phone}</div>
                        ${contact.email ? `<div class="contact-info">✉️ ${contact.email}</div>` : ''}
                        <span class="priority-badge priority-${contact.priority}">
                            Priority ${contact.priority}
                        </span>
                    </div>
                `).join('');
            }
            console.log('✅ Contacts displayed');
        }
    } catch (error) {
        console.error('❌ Error loading contacts:', error);
    }
}

// Handle Contact Submit
async function handleContactSubmit(event) {
    event.preventDefault();
    showLoading();
    
    const contactData = {
        name: document.getElementById('contactName').value,
        relation: document.getElementById('contactRelation').value,
        phone: document.getElementById('contactPhone').value,
        email: document.getElementById('contactEmail').value || null,
        priority: parseInt(document.getElementById('contactPriority').value)
    };
    
    try {
        const response = await fetch(`${API_URL}/api/contacts?token=${authToken}`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(contactData)
        });
        
        if (response.ok) {
            showToast('Contact added successfully!', 'success');
            
            // Reset form
            event.target.reset();
            
            // Reload contacts
            await loadContacts();
        } else {
            const data = await response.json();
            showToast(data.detail || 'Failed to add contact', 'error');
        }
    } catch (error) {
        showToast('Network error. Please try again.', 'error');
    } finally {
        hideLoading();
    }
}

// Delete Contact
async function deleteContact(contactId) {
    if (!confirm('Are you sure you want to delete this contact?')) {
        return;
    }
    
    showLoading();
    
    try {
        const response = await fetch(`${API_URL}/api/contacts/${contactId}?token=${authToken}`, {
            method: 'DELETE'
        });
        
        if (response.ok) {
            showToast('Contact deleted successfully!', 'success');
            await loadContacts();
        } else {
            showToast('Failed to delete contact', 'error');
        }
    } catch (error) {
        showToast('Network error. Please try again.', 'error');
    } finally {
        hideLoading();
    }
}

// Load Logs
async function loadLogs() {
    try {
        console.log('📊 Loading logs...');
        const response = await fetch(`${API_URL}/api/logs?token=${authToken}`);
        
        if (response.ok) {
            const data = await response.json();
            const logs = data.logs || [];
            console.log('📥 Logs loaded:', logs.length);
            
            // Update dashboard count
            const accessCountDisplay = document.getElementById('accessCountDisplay');
            if (accessCountDisplay) {
                accessCountDisplay.textContent = logs.length;
            }
            
            // Display logs
            const logsList = document.getElementById('logsList');
            if (!logsList) {
                console.warn('⚠️ logsList element not found');
                return;
            }
            
            if (logs.length === 0) {
                logsList.innerHTML = `
                    <div class="empty-state">
                        <div class="empty-state-icon">📊</div>
                        <div class="empty-state-text">No access logs yet</div>
                        <div class="empty-state-subtext">When someone scans your QR code, it will be logged here</div>
                    </div>
                `;
            } else {
                logsList.innerHTML = logs.map(log => {
                    const date = new Date(log.timestamp);
                    return `
                        <div class="log-item">
                            <div class="log-info">
                                <div class="log-type">${log.access_type}</div>
                                <div class="log-details">Accessed by: ${log.accessed_by}</div>
                            </div>
                            <div class="log-time">${date.toLocaleString()}</div>
                        </div>
                    `;
                }).join('');
            }
            console.log('✅ Logs displayed');
        }
    } catch (error) {
        console.error('❌ Error loading logs:', error);
    }
}

// Show Section
function showSection(sectionName) {
    console.log('📍 Showing section:', sectionName);
    
    try {
        // Hide all sections
        document.querySelectorAll('.section').forEach(section => {
            section.style.display = 'none';
        });
        
        // Remove active class from all nav links
        document.querySelectorAll('.nav-link').forEach(link => {
            link.classList.remove('active');
        });
        
        // Show selected section
        const targetSection = document.getElementById(sectionName);
        if (targetSection) {
            targetSection.style.display = 'block';
            console.log('✅ Section displayed:', sectionName);
        } else {
            console.error('❌ Section not found:', sectionName);
        }
        
        // Add active class to nav link if available (only when called from nav click)
        // Don't try to access event.target as it may not exist
    } catch (error) {
        console.error('❌ Error showing section:', error);
    }
}

// Download QR Code
function downloadQR() {
    const qrImage = document.getElementById('qrCodeImage');
    const link = document.createElement('a');
    link.download = 'emergency-card-qr.png';
    link.href = qrImage.src;
    link.click();
    showToast('QR code downloaded!', 'success');
}

// Logout
function logout() {
    localStorage.removeItem('authToken');
    authToken = null;
    currentUser = null;
    
    document.getElementById('authSection').style.display = 'flex';
    document.getElementById('appSection').style.display = 'none';
    document.getElementById('navbar').style.display = 'none';
    
    // Reset forms
    document.querySelectorAll('form').forEach(form => form.reset());
    
    showToast('Logged out successfully', 'success');
}
