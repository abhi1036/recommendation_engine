# config.py
import os
from dotenv import load_dotenv

load_dotenv()  # Load from .env

# Default DATABASE_URL - override in .env
DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql://postgres:password@localhost:5432/happywedz"
)
SECRET_KEY = os.getenv("SECRET_KEY", "my_super_secret_key")

class Config:
    # Use explicit environment variable `DATABASE_URL` if present
    SQLALCHEMY_DATABASE_URI = os.getenv("DATABASE_URL", DATABASE_URL)
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SECRET_KEY = os.getenv("SECRET_KEY", SECRET_KEY)
    JSON_SORT_KEYS = False
