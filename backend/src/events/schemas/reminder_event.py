"""
Reminder Event Schema for Kafka in the event-driven task management system.
"""
from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class ReminderEventSchema(BaseModel):
    """
    Schema for reminder events in the event-driven task management system.
    """
    task_id: int  # Unique identifier for the task
    title: str  # Title of the task
    due_at: Optional[datetime]  # Date and time when the task is due
    remind_at: Optional[datetime]  # Date and time when the user should be reminded
    user_id: str  # Identifier of the user who owns the task
    timestamp: Optional[datetime]  # ISO-8601 timestamp when the reminder event was created

    class Config:
        json_encoders = {
            datetime: lambda v: v.isoformat() + "Z"  # ISO 8601 format with Z suffix
        }