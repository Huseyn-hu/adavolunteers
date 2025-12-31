"""
Main routes for the ADA Volunteers application.

This file contains the primary routes for the application, such as the homepage
and user registration. It uses a Flask Blueprint to organize these routes.
"""

from flask import Blueprint, render_template, request, flash, redirect, url_for
from app import db
from app.models import User

main = Blueprint('main', __name__)


@main.route('/')
@main.route('/index')
def index():
    """Renders the main home/index page."""
    return render_template('index.html', title='Home')


@main.route('/register', methods=['GET', 'POST'])
def register():
    """
    Handles user registration.
    Validates that the email is from the '@ada.edu.az' domain.
    """
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email', '').lower() # Use .lower() for case-insensitive check
        password = request.form.get('password')

        # --- Gatekeeper Logic ---
        if not email.endswith('@ada.edu.az'):
            flash('Registration is restricted to ADA University emails only!', 'error')
            return redirect(url_for('main.register'))
        # --- End Gatekeeper ---

        if User.query.filter_by(email=email).first():
            flash('This email address is already registered.', 'error')
            return redirect(url_for('main.register'))

        # Create new user and save to database
        new_user = User(name=name, email=email)
        new_user.set_password(password)
        db.session.add(new_user)
        db.session.commit()

        flash('Congratulations, you are now a registered volunteer!', 'info')
        # In the future, this would redirect to a login page
        return redirect(url_for('main.index'))

    return render_template('register.html', title='Register')