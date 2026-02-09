"""
Task model with enhanced metadata capabilities for the event-driven task management system.
"""
from sqlmodel import SQLModel, Field
from datetime import datetime
from typing import Optional
import json


class Task(SQLModel, table=True):
    __tablename__ = "tasks"
    __table_args__ = {"extend_existing": True}

    id: int = Field(default=None, primary_key=True, index=True)
    title: str = Field(max_length=255, nullable=False)
    description: Optional[str] = Field(default=None)
    status: str = Field(default="pending", max_length=20)  # pending, in_progress, completed
    priority: str = Field(default="medium", max_length=10)  # high, medium, low
    tags: Optional[str] = Field(default=None)  # JSON string of tags associated with the task
    due_at: Optional[datetime] = Field(default=None)  # Date and time when the task is due
    remind_at: Optional[datetime] = Field(default=None)  # Date and time when the user wants to be reminded
    user_id: str  # Identifier of the user who owns the task
    is_recurring: bool = Field(default=False)  # Flag indicating if the task recurs
    recurrence_pattern: Optional[str] = Field(default=None, max_length=20)  # Pattern for recurrence (daily, weekly, monthly)
    created_at: Optional[datetime] = Field(default_factory=datetime.utcnow)
    updated_at: Optional[datetime] = Field(default=None)
    completed_at: Optional[datetime] = Field(default=None)

    def __repr__(self):
        return f"<Task(id={self.id}, title='{self.title}', user_id='{self.user_id}')>"