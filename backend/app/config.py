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
