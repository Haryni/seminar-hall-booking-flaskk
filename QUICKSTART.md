# QUICK START GUIDE

## 🚀 Get Started in 3 Minutes

### Step 1: Install Dependencies (1 minute)

```bash
cd "c:\Users\HARYNI\OneDrive\Desktop\seminar hall booking app"
pip install -r requirements.txt
```

### Step 2: Run the Application (1 minute)

```bash
python app.py
```

You should see:

```
 * Running on http://localhost:5000
 * Press CTRL+C to quit
```

### Step 3: Open in Browser (30 seconds)

- Open your browser and go to: `http://localhost:5000`
- You're ready to go!

---

## 👤 Default Login Credentials

### Main Admin Login

- **Username**: `admin`
- **Password**: `admin123`
- **URL**: http://localhost:5000/login → Select "Main Admin"

---

## 📋 Complete User Flow

### Scenario 1: Approve a Hall Admin & Create Bookings

#### 1. **Main Admin Setup** (First Time Only)

- Login as Main Admin (admin / admin123)
- Go to Dashboard
- Approve seminar hall admins who registered
- Seminar halls become available

#### 2. **Professor Workflow**

- Register as Professor: http://localhost:5000/register
- Login with credentials
- Click "Book Hall"
- Fill in event details
- Upload supporting document
- Submit booking request

#### 3. **Hall Admin Workflow**

- Register as Hall Admin: http://localhost:5000/register-hall-admin
- Wait for Main Admin approval
- Login with credentials
- View pending bookings
- Approve or reject with reason

#### 4. **Back to Professor**

- Check dashboard for booking status
- View rejection reason if rejected

---

## 🎯 Test Users

Create these accounts to test the full workflow:

### Professor 1

- Username: `prof_john`
- Email: `john@college.edu`
- Department: Computer Science
- Password: `password123`

### Hall Admin (After Main Admin Approval)

- Username: `admin_hall1`
- Email: `admin1@college.edu`
- Hall: Seminar Hall 1
- Password: `password123`

---

## 🎨 Browser Testing Checklist

- [ ] Home page loads with feature cards
- [ ] Login page works for all 3 roles
- [ ] Professor registration successful
- [ ] Hall admin registration successful
- [ ] Professor can book a hall
- [ ] File upload works
- [ ] Hall admin can approve bookings
- [ ] Hall admin can reject bookings with reason
- [ ] Main admin can approve/reject admins
- [ ] Rejection reasons visible to professors

---

## 📁 Application Folder Structure

```
seminar hall booking app/
├── app.py                    ← Main application file
├── database.py              ← Database models
├── config.py                ← Configuration
├── requirements.txt         ← Dependencies
├── README.md                ← Full documentation
├── QUICKSTART.md            ← This file
├── templates/               ← HTML templates
│   ├── base.html
│   ├── index.html
│   ├── login.html
│   ├── register.html
│   ├── register_hall_admin.html
│   ├── dashboard_*.html
│   ├── booking_*.html
│   └── ...
├── static/
│   └── style.css           ← Styling
├── uploads/                ← User uploaded files
└── seminar_hall_booking.db ← Database (auto-created)
```

---

## 🔧 Troubleshooting

### Issue: "Address already in use"

**Solution**: Port 5000 is taken. Use a different port:

```bash
python -c "from app import app; app.run(debug=True, port=5001)"
```

### Issue: Module not found error

**Solution**: Make sure you installed requirements:

```bash
pip install -r requirements.txt
```

### Issue: Database corruption

**Solution**: Delete `seminar_hall_booking.db` and restart:

```bash
del seminar_hall_booking.db
python app.py
```

### Issue: Upload folder permission error

**Solution**: Ensure you have write access to the folder or create uploads folder:

```bash
mkdir uploads
```

---

## 📖 Feature Summary

✅ **Professor Features**

- Register & Login
- Browse available halls
- Submit booking requests with documents
- Track booking status
- Download rejection reasons

✅ **Hall Admin Features**

- Register & Login (requires approval)
- View pending bookings
- Approve/Reject with reason
- Download professor documents

✅ **Main Admin Features**

- Approve/Reject new hall admins
- Manage seminar halls
- System-wide analytics
- Dashboard with statistics

---

## 🎓 Understanding the System

### 10 Seminar Halls

The system comes pre-configured with 10 seminar halls:

- Seminar Hall 1 through Seminar Hall 10
- Each can have one admin
- Only approved halls are visible to professors

### Booking Workflow

```
Professor submits booking
            ↓
Hall Admin reviews booking
            ↓
    Approved OR Rejected
            ↓
Professor sees result
```

### Admin Approval Workflow

```
Hall Admin registers
            ↓
Main Admin sees pending approval
            ↓
Main Admin approves/rejects
            ↓
Hall Admin can login (if approved)
```

---

## ⚡ Quick Commands Reference

| Action              | Command                                    |
| ------------------- | ------------------------------------------ |
| Start app           | `python app.py`                            |
| Stop app            | Press `CTRL+C`                             |
| Install deps        | `pip install -r requirements.txt`          |
| Reset database      | `del seminar_hall_booking.db` then restart |
| Access app          | http://localhost:5000                      |
| Main admin          | /login (username: admin)                   |
| Professor register  | /register                                  |
| Hall admin register | /register-hall-admin                       |

---

## 🎉 You're All Set!

The application is fully functional and ready to use. Start with the main admin account to approve seminar hall admins, then test as a professor to create bookings!

**Need help?** Check the full README.md file for detailed documentation.

---

_Happy bookings! 📚_
