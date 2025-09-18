import os
from dotenv import load_dotenv

load_dotenv()  # Load environment variables from .env file
SQLALCHEMY_DATABASE_URI = os.getenv(
    "DATABASE_URI"  # , "postgresql://postgres:Nopassword%4003@localhost:5432/postgres"
)
# SQLALCHEMY_TRACK_MODIFICATIONS = False
