"""
Database configuration module for the Todo application.
This module handles database connection settings and configurations.
"""

import os
from dotenv import load_dotenv
from sqlmodel import SQLModel
from sqlmodel import create_engine

# Load environment variables from .env file
load_dotenv()

# Database configuration
DATABASE_URL = os.getenv("DATABASE_URL")

if not DATABASE_URL:
    raise ValueError("DATABASE_URL environment variable is not set")

# Create the database engine
engine = create_engine(DATABASE_URL, echo=True)  # echo=True for debugging

# Expose the Base class (SQLModel's metadata)
Base = SQLModel