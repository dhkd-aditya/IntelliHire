import os
from dotenv import load_dotenv

# Load variables from the .env file
load_dotenv()

# MySQL database configuration
DB_HOST = os.getenv("DB_HOST", "localhost")

DB_PORT = int(os.getenv("DB_PORT", "3306"))

DB_NAME = os.getenv("DB_NAME", "intellihire_db")

DB_USER = os.getenv("DB_USER", "root")

DB_PASSWORD = os.getenv("DB_PASSWORD", "")





from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

# Path(__file__)->identifies current path 
# .resolve()->returns absolute path of the file
# .parent->returns parent directory of the file

RESUME_STORAGE_DIR = BASE_DIR / "storage" / "resumes"

MAX_RESUME_SIZE = 5 * 1024 * 1024  # 5 MB

ALLOWED_RESUME_EXTENSIONS = {".pdf"}

