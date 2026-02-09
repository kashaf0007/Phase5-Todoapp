"""
TaskEvent model for the event-driven task management system.
Represents events related to tasks (creation, completion, update) that trigger automated behaviors.
"""
from sqlmodel import SQLModel, Field
from datetime import datetime
from typing import Optional


class TaskEvent(SQLModel, table=True):
    __tablename__ = "task_events"
    __table_args__ = {"extend_existing": True}

    id: int = Field(default=None, primary_key=True, index=True)
    event_type: str = Field(max_length=20, nullable=False)  # Type of event (created, updated, completed, deleted)
    task_id: int  # Reference to the task
    task_data: str  # JSON string of task payload at the time of the event
    user_id: str  # Identifier of the user who owns the task
    timestamp: Optional[datetime] = Field(default_factory=datetime.utcnow)  # Time when the event occurred
    processed: bool = Field(default=False)  # Flag indicating if the event was processed
    processed_at: Optional[datetime] = Field(default=None)  # Timestamp when the event was processed

    def __repr__(self):
        return f"<TaskEvent(id={self.id}, event_type='{self.event_type}', task_id={self.task_id}, user_id='{self.user_id}')>"