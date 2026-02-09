"""
Task Event Schema for Kafka in the event-driven task management system.
"""
from pydantic import BaseModel
from typing import Dict, Any
from datetime import datetime


class TaskEventSchema(BaseModel):
    """
    Schema for task events in the event-driven task management system.
    """
    event_type: str  # Type of event (created, updated, completed, deleted)
    task_id: int  # Unique identifier for the task
    task_data: Dict[str, Any]  # Full task payload at the time of the event
    user_id: str  # Identifier of the user who owns the task
    timestamp: datetime  # ISO-8601 timestamp when the event occurred

    class Config:
        json_encoders = {
            datetime: lambda v: v.isoformat() + "Z"  # ISO 8601 format with Z suffix
        }