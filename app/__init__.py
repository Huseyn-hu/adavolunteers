"""
Application Factory for the ADA Volunteers Flask App.

This file initializes the Flask application and brings together all the components
like the database, login manager, and blueprints. Using the application factory
pattern makes the application more modular, scalable, and easier to test.
"""

from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_login import LoginManager
from config import Config

# --------------------------------------------------
# Extension Initialization
# --------------------------------------------------
# These objects are initialized here but are not yet attached to a specific
# Flask application instance. This is a key part of the factory pattern.
# They will be bound to the app inside the create_app function.

# Database ORM
db = SQLAlchemy()

# Database migration engine
migrate = Migrate()

# User session management for logins
login_manager = LoginManager()
# If a user tries to access a page that requires a login and they are not
# logged in, Flask-Login will redirect them to this view. 'auth.login' refers
# to the 'login' function within the 'auth' blueprint we will create later.
login_manager.login_view = 'auth.login'
login_manager.login_message_category = 'info' # Optional: for styling flash messages


# --------------------------------------------------
# Application Factory Function
# --------------------------------------------------

def create_app(config_class=Config):
    """
    Creates and configures an instance of the Flask application.

    Args:
        config_class: The configuration class to use. Defaults to the main
                      Config class from config.py.

    Returns:
        The configured Flask application instance.
    """
    # Initialize the core application
    app = Flask(__name__)

    # Load configuration from the specified config object
    app.config.from_object(config_class)

    # Bind the extensions to the application instance
    db.init_app(app)
    migrate.init_app(app, db)
    login_manager.init_app(app)

    # --- Register Blueprints ---
    # Blueprints are used to organize routes and views. We will register them here
    # as we build out different parts of our application.
    from app.routes import main as main_blueprint
    app.register_blueprint(main_blueprint)

    # The old '/hello' test route is no longer needed as the blueprint provides the root route.
    # @app.route('/hello')
    # def hello():
    #     return "<h1>Hello, ADA Volunteers! App is running.</h1>"


    return app

# Import models here to ensure they are registered with SQLAlchemy.
# This is placed at the bottom to avoid circular import issues, as the
# models will need to import the 'db' object defined above.
from app import models
