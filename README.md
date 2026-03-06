# Seminar Hall Booking System

A comprehensive Flask-based web application for managing seminar hall bookings in a college environment. This system allows professors to request seminar hall bookings, seminar hall admins to approve or reject bookings, and a main admin to manage the entire system.

## Features

### 📚 **For Professors**

- User registration and login
- Browse available seminar halls
- Submit booking requests with:
  - Event name, date, and time
  - Department information
  - Event purpose
  - Document uploads (supporting materials)
- View booking history
- Track booking status (Pending/Approved/Rejected)
- Download rejection reasons from hall admins
- Download attached documents

### 👨‍💼 **For Seminar Hall Admins**

- One admin per seminar hall
- View all pending booking requests
- Approve bookings with one click
- Reject bookings with detailed reasons
- Download supporting documents from professors
- View booking statistics

### 🔐 **For Main Admin**

- Approve/Reject new seminar hall admin registrations
- Manage seminar halls and administrators
- View system-wide statistics
- Monitor all bookings
- Analytics dashboard

## System Architecture

### Database Models

- **MainAdmin**: Main system administrator
- **Professor**: Faculty members who book halls
- **SeminarHall**: 10 available seminar halls
- **SeminarHallAdmin**: Admin for each seminar hall (one per hall)
- **Booking**: Booking records with status tracking

### Authentication

- Separate login for each user role
- Password hashing using Werkzeug security
- Session-based authentication
- Role-based access control

## Installation & Setup

### Prerequisites

- Python 3.7 or higher
- pip (Python package manager)

### Step 1: Clone and Navigate to Project

```bash
cd "c:\Users\HARYNI\OneDrive\Desktop\seminar hall booking app"
```

### Step 2: Create Virtual Environment (Optional but Recommended)

```bash
python -m venv venv
venv\Scripts\activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Run the Application

```bash
python app.py
```

The application will start on `http://localhost:5000`

## Default Login Credentials

### Main Admin

- **Username**: `admin`
- **Password**: `admin123`
- **Role**: Main Administrator

> **Important**: Change these credentials on first login in a production environment!

## First Time Setup

### 1. Login as Main Admin

- Navigate to http://localhost:5000/login
- Select "Main Admin" role
- Use credentials: admin / admin123

### 2. Approve Seminar Hall Admins

- Go to Dashboard
- Review pending hall admin registrations
- Approve or reject registrations
- Once approved, the seminar hall becomes available

### 3. Professors can Register

- Register new professor accounts
- Browse available seminar halls (only approved ones)
- Submit booking requests

### 4. Hall Admins can Login

- Once approved by main admin, hall admins can login
- View and approve/reject booking requests

## File Structure

```
seminar-hall-booking-app/
├── app.py                          # Main Flask application
├── config.py                       # Configuration settings
├── database.py                     # Database models
├── requirements.txt                # Python dependencies
├── templates/                      # HTML templates
│   ├── base.html                  # Base template with navigation
│   ├── index.html                 # Home page
│   ├── login.html                 # Login page
│   ├── register.html              # Professor registration
│   ├── register_hall_admin.html    # Hall admin registration
│   ├── dashboard_professor.html    # Professor dashboard
│   ├── booking_form.html           # Booking request form
│   ├── booking_details_professor.html
│   ├── dashboard_hall_admin.html   # Hall admin dashboard
│   ├── booking_details_admin.html  # Booking details for admins
│   ├── dashboard_main_admin.html   # Main admin dashboard
│   ├── manage_halls.html           # Hall management
│   ├── 404.html                    # 404 error page
│   └── 500.html                    # 500 error page
├── static/                         # Static files
│   └── style.css                   # Stylesheet
├── uploads/                        # Uploaded documents storage
└── seminar_hall_booking.db         # SQLite database (auto-created)
```

## How to Use

### For Professors

1. **Register**
   - Click "Register as Professor"
   - Fill in username, email, department, and password
   - Submit to complete registration

2. **Login**
   - Select "Professor" role
   - Enter credentials
   - Access your dashboard

3. **Book a Hall**
   - Click "Book Hall" from navigation
   - Select desired seminar hall
   - Fill in event details:
     - Event name
     - Department
     - Purpose of event
     - Date and time
     - Optional: Upload supporting document
   - Submit request

4. **Track Bookings**
   - View all bookings on dashboard
   - Click "View" to see detailed information
   - Check approval status and rejection reasons

### For Seminar Hall Admins

1. **Register**
   - Click "Register as Hall Admin"
   - Select your seminar hall
   - Fill in credentials
   - Wait for main admin approval

2. **Login (After Approval)**
   - Select "Seminar Hall Admin" role
   - Enter credentials
   - Access your dashboard

3. **Manage Bookings**
   - View all pending, approved, and rejected bookings
   - Click "View" on any booking to see details
   - Download supporting documents from professors
   - Approve or reject bookings with reason

### For Main Admin

1. **Login**
   - Select "Main Admin" role
   - Use default credentials
   - Access admin dashboard

2. **Approve Hall Admins**
   - View pending approvals
   - Click "Approve" or "Reject"
   - Approved admins can now login

3. **Manage System**
   - View statistics
   - Access hall management
   - Monitor all bookings in the system

## Document Upload

- Professors can upload supporting documents (max 16MB)
- Allowed formats: PDF, DOC, DOCX, TXT, JPG, JPEG, PNG
- Uploaded files are stored in the `uploads/` folder
- Hall admins can download and view documents

## Key Technologies

- **Backend**: Flask 2.3.3
- **Database**: SQLite
- **ORM**: SQLAlchemy
- **Frontend**: HTML5, CSS3
- **Security**: Werkzeug password hashing

## Customization

### Change Secret Key (For Production)

Edit `config.py`:

```python
SECRET_KEY = 'your-new-secret-key-here'
```

### Modify File Upload Settings

Edit `config.py`:

```python
MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # Max file size
ALLOWED_EXTENSIONS = {'pdf', 'doc', 'docx', 'txt', 'jpg', 'jpeg', 'png'}
```

### Add More Seminar Halls

Edit `app.py` in the `create_tables()` function to change the number of halls created.

## Troubleshooting

### Port Already in Use

If port 5000 is already in use, modify `app.py`:

```python
if __name__ == '__main__':
    app.run(debug=True, port=5001)  # Use different port
```

### Database Issues

To reset the database:

1. Delete `seminar_hall_booking.db`
2. Restart the application

### File Upload Issues

- Ensure `uploads/` folder has write permissions
- Check file size is under 16MB
- Verify file extension is in allowed list

## Security Considerations

- Change the default admin password immediately
- Use HTTPS in production
- Implement email verification for registrations
- Add rate limiting for login attempts
- Consider adding audit logs for sensitive operations

## Future Enhancements

- Email notifications for booking status changes
- Calendar view for bookings
- Booking cancellation by professors
- Export reports
- Multi-day event support
- Booking time slot conflicts detection
- User profile management
- Admin activity logs
- Email reminders

## Support

For issues or questions, review the application logs and database queries. Debug mode is enabled by default.

## License

This project is built for educational purposes.

---

**Version**: 1.0
**Last Updated**: March 2024
**Created by**: Your Name
