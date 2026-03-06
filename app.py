from flask import Flask, render_template, request, redirect, url_for, session, flash, send_file
from database import db, MainAdmin, SeminarHall, SeminarHallAdmin, Professor, Booking
from config import Config, allowed_file
import os
from werkzeug.utils import secure_filename
from functools import wraps
from datetime import datetime

app = Flask(__name__)
app.config.from_object(Config)
db.init_app(app)

# Create uploads folder if it doesn't exist
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

# ==================== DECORATORS ====================

def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            flash('Please login first', 'error')
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

def role_required(role):
    def decorator(f):
        @wraps(f)
        def decorated_function(*args, **kwargs):
            if 'user_role' not in session or session['user_role'] != role:
                flash('You do not have permission to access this page', 'error')
                return redirect(url_for('index'))
            return f(*args, **kwargs)
        return decorated_function
    return decorator

# ==================== INITIALIZATION ====================

@app.before_request
def create_tables():
    with app.app_context():
        db.create_all()
        # Create main admin if doesn't exist
        if MainAdmin.query.first() is None:
            admin = MainAdmin(username='admin', email='admin@college.edu')
            admin.set_password('admin123')
            db.session.add(admin)
            db.session.commit()
        
        # Create seminar halls if they don't exist
        if SeminarHall.query.count() == 0:
            hall_names = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J']
            for name in hall_names:
                hall = SeminarHall(name=f'Seminar Hall {name}', capacity=50)
                db.session.add(hall)
            db.session.commit()

# ==================== AUTHENTICATION ROUTES ====================

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        role = request.form.get('role')
        username = request.form.get('username')
        password = request.form.get('password')
        
        if role == 'professor':
            user = Professor.query.filter_by(username=username).first()
            if user and user.check_password(password):
                session['user_id'] = user.id
                session['user_role'] = 'professor'
                session['username'] = user.username
                flash('Login successful', 'success')
                return redirect(url_for('professor_dashboard'))
        
        elif role == 'hall_admin':
            user = SeminarHallAdmin.query.filter_by(username=username).first()
            if user and user.check_password(password):
                if not user.is_approved:
                    flash('Your account is not yet approved by main admin', 'error')
                    return redirect(url_for('login'))
                session['user_id'] = user.id
                session['user_role'] = 'hall_admin'
                session['username'] = user.username
                session['hall_id'] = user.hall_id
                flash('Login successful', 'success')
                return redirect(url_for('hall_admin_dashboard'))
        
        elif role == 'main_admin':
            user = MainAdmin.query.filter_by(username=username).first()
            if user and user.check_password(password):
                session['user_id'] = user.id
                session['user_role'] = 'main_admin'
                session['username'] = user.username
                flash('Login successful', 'success')
                return redirect(url_for('main_admin_dashboard'))
        
        flash('Invalid username or password', 'error')
    
    return render_template('login.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form.get('username')
        email = request.form.get('email')
        password = request.form.get('password')
        confirm_password = request.form.get('confirm_password')
        department = request.form.get('department')
        
        if password != confirm_password:
            flash('Passwords do not match', 'error')
            return redirect(url_for('register'))
        
        if Professor.query.filter_by(username=username).first():
            flash('Username already exists', 'error')
            return redirect(url_for('register'))
        
        if Professor.query.filter_by(email=email).first():
            flash('Email already exists', 'error')
            return redirect(url_for('register'))
        
        professor = Professor(username=username, email=email, department=department)
        professor.set_password(password)
        db.session.add(professor)
        db.session.commit()
        
        flash('Registration successful! Please login', 'success')
        return redirect(url_for('login'))
    
    return render_template('register.html')

@app.route('/register-hall-admin', methods=['GET', 'POST'])
def register_hall_admin():
    if request.method == 'POST':
        hall_id = request.form.get('hall_id')
        username = request.form.get('username')
        email = request.form.get('email')
        password = request.form.get('password')
        confirm_password = request.form.get('confirm_password')
        
        if password != confirm_password:
            flash('Passwords do not match', 'error')
            return redirect(url_for('register_hall_admin'))
        
        if SeminarHallAdmin.query.filter_by(username=username).first():
            flash('Username already exists', 'error')
            return redirect(url_for('register_hall_admin'))
        
        if SeminarHallAdmin.query.filter_by(email=email).first():
            flash('Email already exists', 'error')
            return redirect(url_for('register_hall_admin'))
        
        hall = SeminarHall.query.get(hall_id)
        if hall and hall.hall_admin:
            flash('This seminar hall already has an admin', 'error')
            return redirect(url_for('register_hall_admin'))
        
        hall_admin = SeminarHallAdmin(
            hall_id=hall_id,
            username=username,
            email=email,
            is_approved=False
        )
        hall_admin.set_password(password)
        db.session.add(hall_admin)
        db.session.commit()
        
        flash('Registration successful! Waiting for main admin approval', 'success')
        return redirect(url_for('login'))
    
    halls = SeminarHall.query.filter(
        ~db.exists(db.select(SeminarHallAdmin.id).where(SeminarHallAdmin.hall_id == SeminarHall.id))
    ).all()
    
    return render_template('register_hall_admin.html', halls=halls)

@app.route('/logout')
def logout():
    session.clear()
    flash('Logged out successfully', 'success')
    return redirect(url_for('index'))

# ==================== PROFESSOR ROUTES ====================

@app.route('/professor/dashboard')
@login_required
@role_required('professor')
def professor_dashboard():
    professor_id = session['user_id']
    bookings = Booking.query.filter_by(professor_id=professor_id).order_by(Booking.created_at.desc()).all()
    return render_template('dashboard_professor.html', bookings=bookings)

@app.route('/professor/book-hall', methods=['GET', 'POST'])
@login_required
@role_required('professor')
def book_hall():
    if request.method == 'POST':
        hall_id = request.form.get('hall_id')
        event_name = request.form.get('event_name')
        department = request.form.get('department')
        purpose = request.form.get('purpose')
        event_date = request.form.get('event_date')
        event_time = request.form.get('event_time')
        
        # Handle file upload
        document_filename = None
        document_filepath = None
        
        if 'document' in request.files:
            file = request.files['document']
            if file and file.filename != '' and allowed_file(file.filename):
                filename = secure_filename(file.filename)
                timestamp = datetime.now().strftime('%Y%m%d_%H%M%S_')
                filename = timestamp + filename
                filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
                file.save(filepath)
                document_filename = filename
                document_filepath = filepath
        
        booking = Booking(
            professor_id=session['user_id'],
            hall_id=hall_id,
            event_name=event_name,
            department=department,
            purpose=purpose,
            event_date=datetime.strptime(event_date, '%Y-%m-%d').date(),
            event_time=datetime.strptime(event_time, '%H:%M').time(),
            document_filename=document_filename,
            document_filepath=document_filepath,
            status='pending'
        )
        
        db.session.add(booking)
        db.session.commit()
        
        flash('Booking submitted successfully! Waiting for approval', 'success')
        return redirect(url_for('professor_dashboard'))
    
    halls = SeminarHall.query.filter_by(is_approved=True).all()
    return render_template('booking_form.html', halls=halls)

@app.route('/professor/booking/<int:booking_id>')
@login_required
@role_required('professor')
def view_booking_professor(booking_id):
    booking = Booking.query.get_or_404(booking_id)
    if booking.professor_id != session['user_id']:
        flash('You do not have permission to view this booking', 'error')
        return redirect(url_for('professor_dashboard'))
    
    return render_template('booking_details_professor.html', booking=booking)

@app.route('/professor/download-document/<int:booking_id>')
@login_required
@role_required('professor')
def download_document_professor(booking_id):
    booking = Booking.query.get_or_404(booking_id)
    if booking.professor_id != session['user_id']:
        flash('You do not have permission to download this document', 'error')
        return redirect(url_for('professor_dashboard'))
    
    if booking.document_filepath and os.path.exists(booking.document_filepath):
        return send_file(booking.document_filepath, as_attachment=True, download_name=booking.document_filename)
    
    flash('Document not found', 'error')
    return redirect(url_for('view_booking_professor', booking_id=booking_id))

# ==================== SEMINAR HALL ADMIN ROUTES ====================

@app.route('/hall-admin/dashboard')
@login_required
@role_required('hall_admin')
def hall_admin_dashboard():
    hall_id = session['hall_id']
    bookings = Booking.query.filter_by(hall_id=hall_id).order_by(Booking.created_at.desc()).all()
    pending_bookings = Booking.query.filter_by(hall_id=hall_id, status='pending').count()
    approved_bookings = Booking.query.filter_by(hall_id=hall_id, status='approved').count()
    rejected_bookings = Booking.query.filter_by(hall_id=hall_id, status='rejected').count()
    
    return render_template('dashboard_hall_admin.html', 
                         bookings=bookings,
                         pending_bookings=pending_bookings,
                         approved_bookings=approved_bookings,
                         rejected_bookings=rejected_bookings)

@app.route('/hall-admin/booking/<int:booking_id>')
@login_required
@role_required('hall_admin')
def view_booking_admin(booking_id):
    booking = Booking.query.get_or_404(booking_id)
    if booking.hall_id != session['hall_id']:
        flash('You do not have permission to view this booking', 'error')
        return redirect(url_for('hall_admin_dashboard'))
    
    return render_template('booking_details_admin.html', booking=booking)

@app.route('/hall-admin/approve-booking/<int:booking_id>', methods=['POST'])
@login_required
@role_required('hall_admin')
def approve_booking(booking_id):
    booking = Booking.query.get_or_404(booking_id)
    if booking.hall_id != session['hall_id']:
        flash('You do not have permission to approve this booking', 'error')
        return redirect(url_for('hall_admin_dashboard'))
    
    booking.status = 'approved'
    booking.updated_at = datetime.utcnow()
    db.session.commit()
    
    flash(f'Booking for {booking.event_name} approved successfully', 'success')
    return redirect(url_for('hall_admin_dashboard'))

@app.route('/hall-admin/reject-booking/<int:booking_id>', methods=['POST'])
@login_required
@role_required('hall_admin')
def reject_booking(booking_id):
    booking = Booking.query.get_or_404(booking_id)
    if booking.hall_id != session['hall_id']:
        flash('You do not have permission to reject this booking', 'error')
        return redirect(url_for('hall_admin_dashboard'))
    
    rejection_reason = request.form.get('rejection_reason')
    if not rejection_reason:
        flash('Please provide a rejection reason', 'error')
        return redirect(url_for('view_booking_admin', booking_id=booking_id))
    
    booking.status = 'rejected'
    booking.rejection_reason = rejection_reason
    booking.updated_at = datetime.utcnow()
    db.session.commit()
    
    flash(f'Booking for {booking.event_name} rejected', 'success')
    return redirect(url_for('hall_admin_dashboard'))

@app.route('/hall-admin/download-document/<int:booking_id>')
@login_required
@role_required('hall_admin')
def download_document_admin(booking_id):
    booking = Booking.query.get_or_404(booking_id)
    if booking.hall_id != session['hall_id']:
        flash('You do not have permission to download this document', 'error')
        return redirect(url_for('hall_admin_dashboard'))
    
    if booking.document_filepath and os.path.exists(booking.document_filepath):
        return send_file(booking.document_filepath, as_attachment=True, download_name=booking.document_filename)
    
    flash('Document not found', 'error')
    return redirect(url_for('view_booking_admin', booking_id=booking_id))

# ==================== MAIN ADMIN ROUTES ====================

@app.route('/main-admin/dashboard')
@login_required
@role_required('main_admin')
def main_admin_dashboard():
    pending_hall_admins = SeminarHallAdmin.query.filter_by(is_approved=False).all()
    approved_hall_admins = SeminarHallAdmin.query.filter_by(is_approved=True).all()
    total_bookings = Booking.query.count()
    pending_bookings = Booking.query.filter_by(status='pending').count()
    
    return render_template('dashboard_main_admin.html',
                         pending_hall_admins=pending_hall_admins,
                         approved_hall_admins=approved_hall_admins,
                         total_bookings=total_bookings,
                         pending_bookings=pending_bookings)

@app.route('/main-admin/approve-hall-admin/<int:admin_id>', methods=['POST'])
@login_required
@role_required('main_admin')
def approve_hall_admin(admin_id):
    hall_admin = SeminarHallAdmin.query.get_or_404(admin_id)
    hall_admin.is_approved = True
    

    # Also approve the seminar hall
    hall = SeminarHall.query.get(hall_admin.hall_id)
    if hall:
        hall.is_approved = True
    
    db.session.commit()
    flash(f'Approved {hall_admin.username} for {hall.name}', 'success')
    return redirect(url_for('main_admin_dashboard'))

@app.route('/main-admin/reject-hall-admin/<int:admin_id>', methods=['POST'])
@login_required
@role_required('main_admin')
def reject_hall_admin(admin_id):
    hall_admin = SeminarHallAdmin.query.get_or_404(admin_id)
    db.session.delete(hall_admin)
    db.session.commit()
    flash('Rejected and deleted hall admin account', 'success')
    return redirect(url_for('main_admin_dashboard'))

@app.route('/main-admin/manage-halls')
@login_required
@role_required('main_admin')
def manage_halls():
    halls = SeminarHall.query.all()
    return render_template('manage_halls.html', halls=halls)

# ==================== ERROR HANDLERS ====================

@app.errorhandler(404)
def not_found(error):
    return render_template('404.html'), 404

@app.errorhandler(500)
def server_error(error):
    return render_template('500.html'), 500

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True, host='127.0.0.1', port=5001)
