"""
Application configuration.
Loads environment variables from .env (if present) with safe defaults.
"""

import os
from pathlib import Path
from dotenv import load_dotenv

BACKEND_DIR = Path(__file__).resolve().parent
PROJECT_DIR = BACKEND_DIR.parent

# Load .env from project root first, then backend/ if present
load_dotenv(PROJECT_DIR / ".env")
load_dotenv(BACKEND_DIR / ".env")

MONGO_URI = os.environ.get("MONGO_URI", "").strip()
GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY", "").strip()

JWT_SECRET_KEY = os.environ.get("JWT_SECRET_KEY", "intelliform-dev-jwt-secret-change-me")
JWT_TOKEN_EXPIRY_HOURS = int(os.environ.get("JWT_TOKEN_EXPIRY_HOURS", "24"))

FLASK_SECRET_KEY = os.environ.get("FLASK_SECRET_KEY", JWT_SECRET_KEY)
PORT = int(os.environ.get("PORT", "5000"))
DEBUG = os.environ.get("FLASK_DEBUG", "true").lower() in ("1", "true", "yes")

