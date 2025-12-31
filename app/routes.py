"""
Main routes for the ADA Volunteers application.

This file contains the primary routes for the application, such as the homepage.
It uses a Flask Blueprint to organize these routes, which are then registered
with the main application in the app factory.
"""

from flask import Blueprint

# A Blueprint is a way to organize a group of related views and other code.
# Rather than registering views and other code directly with an application,

# they are registered with a blueprint. Then the blueprint is registered with
# the application when it is available in the factory function.
main = Blueprint('main', __name__)


@main.route('/')
@main.route('/index')
def index():
    """
    Renders the main home/index page.
    """
    # This is a simple HTML string for now. Later, this will be replaced
    # with a call to render_template() to serve a full HTML file.
    return "<h1 style='color: #336178;'>Welcome to ADA Volunteers System</h1>"
