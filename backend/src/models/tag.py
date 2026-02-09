"""
Tag model for the event-driven task management system.
Represents a category or label that can be applied to tasks for organization and filtering.
"""
from sqlmodel import SQLModel, Field
from datetime import datetime
from typing import Optional


class Tag(SQLModel, table=True):
    __tablename__ = "tags"
    __table_args__ = {"extend_existing": True}

    id: int = Field(default=None, primary_key=True, index=True)
    name: str = Field(max_length=50, nullable=False)  # Name of the tag
    color: Optional[str] = Field(default=None, max_length=7)  # Color code for the tag (hex format)
    user_id: str  # Identifier of the user who owns the tag
    created_at: Optional[datetime] = Field(default_factory=datetime.utcnow)
    updated_at: Optional[datetime] = Field(default=None)

    def __repr__(self):
        return f"<Tag(id={self.id}, name='{self.name}', user_id='{self.user_id}')>"