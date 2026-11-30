"""
Root Flask entrypoint for zero-config Vercel deployment
and running directly from the IntelliForm-AI project root.
"""

import importlib.util
import os
import sys

ROOT_DIR = os.path.dirname(os.path.abspath(__file__))
BACKEND_DIR = os.path.join(ROOT_DIR, "backend")
if BACKEND_DIR not in sys.path:
    sys.path.insert(0, BACKEND_DIR)

# Load backend/app.py explicitly to avoid circular import when imported as `app`
_backend_app_path = os.path.join(BACKEND_DIR, "app.py")
_spec = importlib.util.spec_from_file_location("intelliform_backend_app", _backend_app_path)
_module = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_module)

app = _module.app

if __name__ == "__main__":
    import config
    app.run(host="0.0.0.0", port=config.PORT, debug=config.DEBUG)

