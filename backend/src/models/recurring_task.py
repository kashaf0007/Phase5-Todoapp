"""
RecurringTaskPattern model for the event-driven task management system.
Defines the recurrence rules for a task (daily, weekly, monthly) and any exceptions.
"""
from sqlmodel import SQLModel, Field
from datetime import datetime
from typing import Optional


class RecurringTaskPattern(SQLModel, table=True):
    __tablename__ = "recurring_task_patterns"
    __table_args__ = {"extend_existing": True}

    id: int = Field(default=None, primary_key=True, index=True)
    task_id: int = Field(foreign_key="tasks.id", nullable=False)  # Reference to the original task
    pattern_type: str = Field(max_length=20, nullable=False)  # Type of recurrence (daily, weekly, monthly)
    interval: int = Field(default=1, nullable=False)  # Interval for recurrence (every N days/weeks/months)
    ends_on: Optional[datetime] = Field(default=None)  # Date when the recurrence should end
    occurrences: Optional[int] = Field(default=None)  # Number of occurrences before stopping
    exceptions: Optional[str] = Field(default=None)  # JSON string of specific dates when the recurrence should not happen
    created_at: Optional[datetime] = Field(default_factory=datetime.utcnow)
    updated_at: Optional[datetime] = Field(default=None)

    def __repr__(self):
        return f"<RecurringTaskPattern(id={self.id}, task_id={self.task_id}, pattern_type='{self.pattern_type}')>"