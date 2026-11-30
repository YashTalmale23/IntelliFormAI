"""
IntelliForm AI — Flask application entry point.
Initializes the database connection, configures templates/static assets,
and registers authentication and form blueprints.
"""

import os
import sys

# Ensure backend/ is on sys.path whether invoked from backend/ or project root
BACKEND_DIR = os.path.dirname(os.path.abspath(__file__))
if BACKEND_DIR not in sys.path:
    sys.path.insert(0, BACKEND_DIR)

from flask import Flask
import config
from models import database
from routes.auth import auth_bp
from routes.form import form_bp

FRONTEND_DIR = os.path.abspath(os.path.join(BACKEND_DIR, "..", "frontend"))
TEMPLATE_DIR = os.path.join(FRONTEND_DIR, "templates")
STATIC_DIR = os.path.join(FRONTEND_DIR, "static")


def create_app():
    """Create and configure the Flask application."""
    app = Flask(
        __name__,
        template_folder=TEMPLATE_DIR,
        static_folder=STATIC_DIR,
    )
    app.secret_key = config.FLASK_SECRET_KEY

    # Initialize MongoDB (falls back to mongomock if MONGO_URI is unset/unreachable)
    database.db, database.users_collection = database.init_db()

    app.register_blueprint(auth_bp)
    app.register_blueprint(form_bp)

    return app


app = create_app()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=config.PORT, debug=config.DEBUG)

