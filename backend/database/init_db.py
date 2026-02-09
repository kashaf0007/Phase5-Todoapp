"""
Database initialization module for the Todo application.
This module handles the creation of database tables.
"""

from sqlmodel import SQLModel
from .connection import engine


def create_db_and_tables():
    """
    Creates all database tables based on SQLModel definitions.
    This function should be called when the application starts.
    """
    # Clear the existing metadata to avoid conflicts
    SQLModel.metadata.clear()

    # Import models to register them with the metadata
    # Import from src directory to ensure all required models are included
    from ..src.models.task import Task
    from ..src.models.recurring_task import RecurringTaskPattern
    from ..src.models.reminder import Reminder
    from ..src.models.tag import Tag
    from ..src.models.task_event import TaskEvent
    from ..src.models.conversation import Conversation
    from ..src.models.message import Message
    from ..src.models.user import User

    SQLModel.metadata.create_all(engine)
    print("Database tables created successfully!")