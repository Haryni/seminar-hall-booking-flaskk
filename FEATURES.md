# FEATURES DOCUMENTATION

## System Overview

The Seminar Hall Booking System is a complete web application for managing seminar hall bookings across a college. It handles three types of users with different permissions and workflows.

---

## User Roles & Permissions

### 1️⃣ PROFESSORS

#### Registration

- Self-registration on the platform
- Requires: username, email, department, password
- No approval needed

#### Dashboard

- View all personal bookings
- Statistics: Pending, Approved, Rejected counts
- Quick action: "New Booking Request" button
- Booking table with status indicators

#### Booking Creation

- Select seminar hall from approved halls only
- Enter event details:
  - Event name (required)
  - Department (required)
  - Purpose of event (text, required)
  - Event date (required)
  - Event time (required)
  - Supporting document (optional - PDF, DOC, DOCX, TXT, JPG, PNG)
- Max file size: 16MB
- Submit booking request

#### Booking Management

- View booking details including:
  - Event information
  - Hall assigned
  - Submission date/time
  - Current status
  - Rejection reason (if rejected)
  - Download attached document
- Statuses: Pending → Approved/Rejected
- No booking cancellation (requires hall admin approval)

---

### 2️⃣ SEMINAR HALL ADMINS

#### Registration

- Register for a specific seminar hall
- Requires: hall selection, username, email, password
- **Important**: Requires Main Admin approval before login
- Can only register if hall has no existing admin

#### Approval Process

- Waits in pending state
- Main Admin receives registration
- Main Admin approves/rejects
- Once approved:
  - Can login
  - Seminar hall becomes visible to professors
  - Can start managing bookings

#### Dashboard

- Hall name display
- Statistics:
  - Pending bookings count
  - Approved bookings count
  - Rejected bookings count
- All bookings table with filters

#### Booking Management

- **View Pending Bookings**
  - Professor name and email
  - Event details
  - Department
  - Download supporting document
  - Date and time

- **Approve Booking**
  - One-click approval
  - Booking status changes to "Approved"
  - Professor gets notification in their dashboard
  - Hall is now booked for that time

- **Reject Booking**
  - Must provide rejection reason
  - Reason displayed to professor
  - Booking status changes to "Rejected"
  - Professor can resubmit or contact admin

#### Booking Statistics

- Real-time counts
- Dashboard overview

---

### 3️⃣ MAIN ADMIN

#### Default Credentials

- Username: `admin`
- Password: `admin123`
- No registration needed (pre-configured)

#### Admin Approval System

- **Pending Hall Admin Approvals**
  - View all pending hall admin registrations
  - See: username, email, hall assigned, registration date
  - Actions: Approve or Reject
- **Approve Action**
  - Hall admin account becomes active
  - Corresponding seminar hall is marked as approved
  - Hall visible to professors
  - Admin can now login

- **Reject Action**
  - Hall admin account is deleted
  - Hall remains unavailable
  - Admin must re-register

#### Approved Admins Management

- View all approved hall admins
- Details: username, email, assigned hall, approval date
- No modification (for audit trail)

#### System Dashboard

- Statistics:
  - Pending approvals count
  - Approved admins count
  - Total bookings count
  - Pending bookings count

#### Hall Management

- Dedicated "Manage Halls" page
- All 10 seminar halls information
- Hall capacity
- Admin assigned (if any)
- Approval status
- Total bookings per hall

---

## Booking Workflow

### Complete Booking Lifecycle

```
STEP 1: PROFESSOR REGISTERS
  ↓
STEP 2: PROFESSOR LOGS IN
  ↓
STEP 3: PROFESSOR BOOKS HALL
  Creates booking with details
  Status: PENDING
  ↓
STEP 4: HALL ADMIN REVIEWS
  Sees pending booking on dashboard
  ↓
STEP 5a: APPROVE
  Status: APPROVED
  Hall is reserved
  ↓
STEP 5b: REJECT
  Provides reason
  Status: REJECTED
  ↓
STEP 6: PROFESSOR CHECKS STATUS
  Sees approval/rejection
  Can download rejection reason if rejected
  Can resubmit if needed
```

---

## Admin Approval Workflow

```
HALL ADMIN REGISTERS
  Waits for approval
  ↓
MAIN ADMIN SEES REGISTRATION
  On dashboard under "Pending Approvals"
  ↓
MAIN ADMIN APPROVES
  Hall admin can login
  Seminar hall becomes visible
  1 admin per hall
  ↓
PROFESSORS CAN NOW BOOK
  See approved halls only
```

---

## Key Features by Page

### Home Page (/)

- Welcome message
- Role-based feature cards
- Links to register/login
- System overview

### Login (/login)

- 3 role selection: Professor, Hall Admin, Main Admin
- Username and password
- Role-specific validation
- Session management

### Register - Professor (/register)

- Username, email, department
- Password confirmation
- Auto-redirect to login
- Validation for duplicate users

### Register - Hall Admin (/register-hall-admin)

- Select seminar hall
- Username, email, password
- Approval pending notification
- Hall availability validation

### Professor Dashboard (/professor/dashboard)

- Booking statistics
- "New Booking" button
- All bookings table
- Status filters

### Book Hall (/professor/book-hall)

- Hall selection dropdown
- Event name input
- Department field
- Purpose textarea
- Date and time pickers
- File upload with drag & drop support
- Submit and cancel buttons

### Hall Admin Dashboard (/hall-admin/dashboard)

- Hall identifier
- Booking statistics
- "View" links for each booking
- Status-based filtering

### Main Admin Dashboard (/main-admin/dashboard)

- Pending approvals table
- Approved admins list
- System statistics
- Quick action buttons

### Manage Halls (/main-admin/manage-halls)

- All halls listing
- Capacity information
- Admin assignment
- Approval status
- Booking count per hall

---

## Document Upload Feature

### Professors Can Upload

- Event details document
- Speaker information
- Agenda or schedule
- Any supporting material

### File Types Allowed

- PDF
- DOC, DOCX
- TXT
- JPG, JPEG, PNG

### File Storage

- Max 16MB per file
- Stored in `/uploads/` folder
- Timestamped to prevent overwrites
- Secure filename handling

### Hall Admin Access

- Download documents
- View before approving
- No deletion/modification permissions

---

## Security Features

### Authentication

- Username/password system
- Salted password hashing (Werkzeug)
- Session-based (server-side)
- Role-based access control

### Authorization

- Route-level decorators
- Role verification on each request
- Redirect unauthorized access
- Flash messages for denied actions

### File Upload Security

- File type validation
- Filename sanitization
- Size limits
- Separate upload folder

### Data Protection

- SQLite with proper models
- Relationship constraints
- Cascading deletes
- Audit trail (timestamps)

---

## Database Schema

### MainAdmin Table

- id, username, email, password_hash, created_at

### Professor Table

- id, username, email, department, password_hash, created_at

### SeminarHall Table

- id, name, description, capacity, is_approved, created_at
- Relationships: hall_admin (1-to-1), bookings (1-to-many)

### SeminarHallAdmin Table

- id, hall_id (FK), username, email, password_hash
- is_approved, created_at

### Booking Table

- id, professor_id (FK), hall_id (FK)
- event_name, department, purpose
- event_date, event_time
- document_filename, document_filepath
- status (pending/approved/rejected)
- rejection_reason, created_at, updated_at

---

## User Experience Features

### Responsive Design

- Mobile-friendly CSS
- Works on desktop, tablet, phone
- Adaptive navigation
- Touch-friendly buttons

### Feedback & Notifications

- Flash messages for actions
- Alert animations
- Auto-disappearing alerts (5 seconds)
- Error handling with custom pages

### Navigation

- Persistent navbar with quick links
- Login/logout functionality
- Role-specific menu items
- Breadcrumb navigation

### Visual Indicators

- Status badges (Pending/Approved/Rejected)
- Color coding
- Icons for actions
- Table row highlighting

---

## Validation Features

### Input Validation

- Required field validation
- Email format validation
- Password confirmation matching
- Date/time format validation

### Business Logic Validation

- One admin per hall
- Prevent duplicate usernames
- Prevent duplicate emails
- Only approved halls visible to professors
- Only approved admins can login

### File Upload Validation

- File type checking
- File size limits
- Filename sanitization
- Directory permissions

---

## Statistics & Analytics

### Professor Dashboard

- Total bookings
- Pending count
- Approved count
- Rejected count

### Hall Admin Dashboard

- Pending bookings for their hall
- Approved bookings for their hall
- Rejected bookings for their hall

### Main Admin Dashboard

- Total registered hall admins
- Pending approvals
- Total system bookings
- Pending bookings system-wide
- Bookings per hall

---

## Error Handling

### 404 Error Page

- "Page Not Found" message
- Link back to home

### 500 Error Page

- "Server Error" message
- Link back to home

### Form Validation

- Client-side HTML5 validation
- Server-side validation
- Clear error messages

### File Upload Errors

- Extension validation
- Size validation
- Permission errors

---

## Accessibility Features

- Semantic HTML structure
- Form labels linked to inputs
- Keyboard navigation support
- Clear color contrast
- Readable fonts and sizes
- Focus indicators on buttons

---

## Performance Considerations

- SQLite for embedded database
- Efficient queries with Flask-SQLAlchemy
- Static file caching via CSS/JS
- Lazy loading where appropriate
- Clean code structure for scalability

---

## Future Enhancement Opportunities

1. **Email Notifications**
   - Booking confirmation emails
   - Approval/rejection notifications
   - Daily digest for admins

2. **Calendar View**
   - Visual booking calendar
   - Conflict detection
   - Availability view

3. **Advanced Features**
   - Multi-day events
   - Recurring bookings
   - Booking search/filter
   - Export to PDF/Excel

4. **Admin Features**
   - Activity logs
   - User management
   - Hall editing
   - Report generation

5. **User Experience**
   - Profile management
   - Booking history
   - Favorites for frequently used halls
   - Dark mode

---

## Testing Checklist

- [ ] User registration all roles
- [ ] Login with each role
- [ ] Session management
- [ ] Booking creation
- [ ] Document upload
- [ ] Admin approval process
- [ ] Booking approval/rejection
- [ ] Permission restrictions
- [ ] Error pages
- [ ] Mobile responsiveness

---

## Configuration Options

See `config.py` for:

- MAX_CONTENT_LENGTH (file upload size)
- ALLOWED_EXTENSIONS (file types)
- SECRET_KEY (session security)
- DATABASE_URI (database location)

---

_Last Updated: March 2024_
_Version: 1.0_
