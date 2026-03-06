from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime

db = SQLAlchemy()

class MainAdmin(db.Model):
    """Main admin account"""
    __tablename__ = 'main_admin'
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

class SeminarHall(db.Model):
    """Seminar hall information"""
    __tablename__ = 'seminar_hall'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(80), nullable=False)
    description = db.Column(db.Text)
    capacity = db.Column(db.Integer)
    is_approved = db.Column(db.Boolean, default=False)  # Approved by main admin
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    hall_admin = db.relationship('SeminarHallAdmin', backref='hall', uselist=False, cascade='all, delete-orphan')
    bookings = db.relationship('Booking', backref='hall', cascade='all, delete-orphan')

class SeminarHallAdmin(db.Model):
    """Seminar hall admin account"""
    __tablename__ = 'seminar_hall_admin'
    id = db.Column(db.Integer, primary_key=True)
    hall_id = db.Column(db.Integer, db.ForeignKey('seminar_hall.id'), unique=True, nullable=False)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    is_approved = db.Column(db.Boolean, default=False)  # Approved by main admin
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

class Professor(db.Model):
    """Professor account"""
    __tablename__ = 'professor'
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    department = db.Column(db.String(100))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    bookings = db.relationship('Booking', backref='professor', cascade='all, delete-orphan')

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

class Booking(db.Model):
    """Seminar hall booking"""
    __tablename__ = 'booking'
    id = db.Column(db.Integer, primary_key=True)
    professor_id = db.Column(db.Integer, db.ForeignKey('professor.id'), nullable=False)
    hall_id = db.Column(db.Integer, db.ForeignKey('seminar_hall.id'), nullable=False)
    
    event_name = db.Column(db.String(150), nullable=False)
    department = db.Column(db.String(100), nullable=False)
    purpose = db.Column(db.Text, nullable=False)
    event_date = db.Column(db.Date, nullable=False)
    event_time = db.Column(db.Time, nullable=False)
    
    document_filename = db.Column(db.String(255))  # Uploaded document
    document_filepath = db.Column(db.String(500))  # Full file path
    
    status = db.Column(db.String(20), default='pending')  # pending, approved, rejected
    rejection_reason = db.Column(db.Text)  # Reason for rejection by admin
    
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
