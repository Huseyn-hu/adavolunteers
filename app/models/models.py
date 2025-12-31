"""
Database Models for the ADA Volunteers Application.

This file defines the data schema for Users, Events, and the association
between them (Attendance). It includes business logic for password management,
email validation, and ensuring data integrity when records are deleted.
"""
import datetime
from sqlalchemy import event
from sqlalchemy.orm import relationship
from werkzeug.security import generate_password_hash, check_password_hash
from flask_login import UserMixin
from app import db, login_manager

# --- Association Model for Many-to-Many Relationship ---

# The Attendance model serves as an "association object". It links a User to an
# Event, but also stores extra data about that specific link, namely the number
# of points the user earned for attending that event.
class Attendance(db.Model):
    __tablename__ = 'attendance'
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), primary_key=True)
    event_id = db.Column(db.Integer, db.ForeignKey('event.id'), primary_key=True)
    points_earned = db.Column(db.Float, nullable=False)

    # Relationships that link back to the User and Event models
    user = relationship("User", back_populates="events_attended")
    event = relationship("Event", back_populates="attendees")


# --- Main Models ---

class User(UserMixin, db.Model):
    """Represents a volunteer user in the system."""
    __tablename__ = 'user'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(128), nullable=False)
    email = db.Column(db.String(128), index=True, unique=True, nullable=False)
    password_hash = db.Column(db.String(256))
    total_points = db.Column(db.Float, default=0.0, nullable=False)

    # This relationship uses the Attendance association model to link Users to the
    # Events they've attended. 'cascade' ensures that if a User is deleted,
    # their attendance records are also deleted.
    events_attended = relationship("Attendance", back_populates="user", cascade="all, delete-orphan")

    def set_password(self, password):
        """Hashes and sets the user's password."""
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        """Checks if a given password matches the user's hashed password."""
        return check_password_hash(self.password_hash, password)

    def is_ada_email(self):
        """Checks if the user's email is a valid ADA University email."""
        return self.email.lower().endswith('@ada.edu.az')

    @property
    def is_coordinator(self):
        """Property to dynamically check if the user is in the Top 10 by points."""
        # Note: This can be performance-intensive if called frequently.
        # It queries all users and ranks them each time it's accessed.
        top_10_ids = [user.id for user in User.query.order_by(User.total_points.desc()).limit(10).all()]
        return self.id in top_10_ids

    @property
    def is_best_volunteer(self):
        """Property to dynamically check if the user is in the Top 3 by points."""
        top_3_ids = [user.id for user in User.query.order_by(User.total_points.desc()).limit(3).all()]
        return self.id in top_3_ids

    def __repr__(self):
        return f'<User {self.name} ({self.email})>'

class Event(db.Model):
    """Represents a volunteer event."""
    __tablename__ = 'event'
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(256), nullable=False)
    date = db.Column(db.DateTime, nullable=False, default=datetime.datetime.utcnow)
    duration_hours = db.Column(db.Float, nullable=False)
    points_per_hour = db.Column(db.Float, nullable=False)

    # Relationship to the Attendance association model.
    attendees = relationship("Attendance", back_populates="event", cascade="all, delete-orphan")

    def __repr__(self):
        return f'<Event {self.title}>'

# --- SQLAlchemy Event Listener (Logic Rule Implementation) ---

@event.listens_for(Event, 'before_delete')
def adjust_points_on_event_delete(mapper, connection, target):
    """
    Logic Rule: Before an Event is deleted, find all users who attended it
    and subtract the points they earned from their total_points.
    This ensures data consistency.
    """
    # 'target' is the Event instance being deleted.
    # We retrieve all attendance records before they are deleted by the cascade.
    attendances = Attendance.query.filter_by(event_id=target.id).all()
    for attendance in attendances:
        user = User.query.get(attendance.user_id)
        if user and user.total_points >= attendance.points_earned:
            user.total_points -= attendance.points_earned
        elif user:
            user.total_points = 0 # Avoids negative points

# --- Flask-Login User Loader ---

@login_manager.user_loader
def load_user(user_id):
    """Required by Flask-Login to retrieve a user from the database by ID."""
    return User.query.get(int(user_id))
