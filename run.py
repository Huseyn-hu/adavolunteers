"""
Entry point for the ADA Volunteers Flask application.

This script imports the application factory 'create_app' from the 'app' package
and runs the Flask development server.

To start the application, ensure your virtual environment is activated and
then execute this file from your terminal:
$ python run.py
"""

from app import create_app

# Create the Flask application instance using the factory function
app = create_app()

if __name__ == '__main__':
    # The __main__ block ensures that this code runs only when the script is
    # executed directly (not when imported as a module).
    print("ADA Volunteers System is starting on http://127.0.0.1:5000")
    print("Navigate to http://127.0.0.1:5000/hello to test the running application.")
    print("Press CTRL+C to stop the server.")


    # Run the application with debug mode enabled.
    # Debug mode provides helpful error pages and automatically reloads the
    # server when code changes are detected.
    # This should ONLY be used for development and NOT in a production environment.
    app.run(debug=True)
