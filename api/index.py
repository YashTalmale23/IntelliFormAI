"""
Vercel serverless entrypoint for IntelliForm AI.
Adds backend/ to sys.path and exposes the Flask `app` WSGI callable.
"""

import os
import sys

BACKEND_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "backend"))
if BACKEND_DIR not in sys.path:
    sys.path.insert(0, BACKEND_DIR)

from app import app

