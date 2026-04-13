"""Configuration module for data processing application."""

import os
from pathlib import Path

# File paths
BASE_DIR = Path(__file__).parent.parent.parent
DATA_DIR = BASE_DIR / "data"
DATA_DIR.mkdir(exist_ok=True)
DATA_FILE = DATA_DIR / "data.json"

# Default credentials (can be overridden by environment variables)
DEFAULT_USERNAME = os.getenv("AUTH_USERNAME", "admin")
DEFAULT_PASSWORD = os.getenv("AUTH_PASSWORD", "12345")

# Application settings
MAX_ITEMS_PER_PAGE = 10
DATE_FORMAT = "%Y-%m-%d %H:%M:%S"
