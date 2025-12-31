import os
from dotenv import load_dotenv

# Find the absolute path of the directory this file is in
basedir = os.path.abspath(os.path.dirname(__file__))

# Load environment variables from a .env file if it exists.
# This is crucial for keeping sensitive information like database credentials
# and secret keys out of the version control system (e.g., Git).
load_dotenv(os.path.join(basedir, '.env'))

class Config:
    """
    Application configuration settings.

    This class centralizes all the configuration for the Flask application,
    making it easy to manage settings for different environments (development,
    testing, production).
    """

    # --- Security Settings ---
    # The SECRET_KEY is crucial for session management, form protection (CSRF),
    # and cryptographic signing. In production, this MUST be set as an
    # environment variable to a long, random, and secret string.
    # For development, a fallback key is provided, but this is insecure and
    # should NOT be used in a live environment.
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'a-super-secret-key-for-development-only'

    # --- Database Settings ---
    # For initial development, we use a simple SQLite database file. This allows
    # for rapid prototyping without a database server. For production, this URI
    # will be changed (via an environment variable) to point to a robust
    # database like PostgreSQL.
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or \
        'sqlite:///' + os.path.join(basedir, 'ada_volunteers.db')

    # Disable an unnecessary feature of Flask-SQLAlchemy that signals the
    # application every time a change is about to be made in the database.
    # Setting this to False improves performance and is the recommended default.
    SQLALCHEMY_TRACK_MODIFICATIONS = False


--------------------------------------------------
How This File Protects Your 'Admin' Password Later
--------------------------------------------------

1.  Abstraction of Secrets:
    This file is designed to read sensitive values (like passwords, API keys, or
    the SECRET_KEY) from the operating system's environment. It does NOT store
    the actual secrets directly.

2.  The .env File (Your Local Secrets Vault):
    In the next stages, you will create a file in your root directory named '.env'.
    This file WILL NOT be tracked by version control (e.g., Git). Inside this
    .env file, you will store your actual secrets, like this:

    # .env file (DO NOT COMMIT THIS FILE)
    SECRET_KEY=your_real_super_long_random_secret_key_goes_here
    DATABASE_URL=postgresql://your_admin_username:your_admin_password@localhost/ada_volunteers_prod

3.  Secure Loading:
    The `load_dotenv()` function at the top of this config.py file securely loads
    the variables from your local .env file into the environment *only when you are
    running the app on your local machine*. In a production environment (like on a
    server), you will set these environment variables directly on the server itself
    for maximum security.

By using this pattern, your code remains clean of any sensitive data. You can safely
commit your code to a public or private repository without ever exposing your
'Admin' password or other critical credentials.
