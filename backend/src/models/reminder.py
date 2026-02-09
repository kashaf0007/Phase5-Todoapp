"""
Reminder model for the event-driven task management system.
Contains the relationship between a task and a specific time when the user should be notified.
"""
from sqlmodel import SQLModel, Field
from datetime import datetime
from typing import Optional


class Reminder(SQLModel, table=True):
    __tablename__ = "reminders"
    __table_args__ = {"extend_existing": True}

    id: int = Field(default=None, primary_key=True, index=True)
    task_id: int = Field(foreign_key="tasks.id", nullable=False)  # Reference to the task
    user_id: str  # Identifier of the user who owns the task
    scheduled_time: datetime  # Time when the reminder should be sent
    sent: bool = Field(default=False)  # Flag indicating if the reminder was sent
    sent_at: Optional[datetime] = Field(default=None)  # Timestamp when the reminder was actually sent
    created_at: Optional[datetime] = Field(default_factory=datetime.utcnow)
    updated_at: Optional[datetime] = Field(default=None)

    def __repr__(self):
        return f"<Reminder(id={self.id}, task_id={self.task_id}, user_id='{self.user_id}', scheduled_time={self.scheduled_time})>"