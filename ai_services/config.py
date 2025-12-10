"""
AI Service Configuration
"""
import os
from dotenv import load_dotenv

load_dotenv()

# Odoo Connection
ODOO_URL = os.getenv("ODOO_URL", "http://localhost:8069")
ODOO_DB = os.getenv("ODOO_DB", "odoo_warehouse")
ODOO_USER = os.getenv("ODOO_USER", "admin")
ODOO_PASSWORD = os.getenv("ODOO_PASSWORD", "admin")

# Model paths
MODEL_DIR = "models"
FORECAST_MODEL_PATH = f"{MODEL_DIR}/forecast_model.pkl"
SLOTTING_MODEL_PATH = f"{MODEL_DIR}/slotting_model.pkl"

# API Settings
API_VERSION = "v1"
API_PREFIX = f"/api/{API_VERSION}"
