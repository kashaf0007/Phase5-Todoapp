
"""
Recurring Task API Endpoints
"""

from typing import Optional
from datetime import datetime
from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel
from sqlmodel import Session, select

from ...database import get_session
from ...models import Task, User
from ..dependencies import get_current_user
from backend.services.recurring_service import RecurringTaskService
from ...models.recurring_task import RecurringTaskPattern


router = APIRouter()


class RecurringTaskPatternCreate(BaseModel):
    """Request model for creating recurring task pattern"""
    task_id: int
    pattern_type: str  # daily, weekly, monthly
    interval: int = 1  # every N days/weeks/months
    ends_on: Optional[datetime] = None  # date when recurrence should end
    occurrences: Optional[int] = None  # number of occurrences before stopping
    exceptions: Optional[list] = None  # specific dates when recurrence should not happen

    class Config:
        json_schema_extra = {
            "example": {
                "task_id": 1,
                "pattern_type": "daily",
                "interval": 1,
                "ends_on": "2023-12-31T23:59:59",
                "occurrences": 10,
                "exceptions": ["2023-12-25", "2024-01-01"]
            }
        }


class RecurringTaskPatternResponse(BaseModel):
    """Response model for recurring task pattern"""
    id: int
    task_id: int
    pattern_type: str
    interval: int
    ends_on: Optional[datetime]
    occurrences: Optional[int]
    exceptions: Optional[list]
    created_at: datetime
    updated_at: Optional[datetime]

    class Config:
        from_attributes = True
        json_encoders = {
            datetime: lambda v: v.isoformat()
        }


@router.post("/{user_id}/recurring", response_model=RecurringTaskPatternResponse, status_code=status.HTTP_201_CREATED)
async def create_recurring_pattern(
    user_id: str,
    pattern_data: RecurringTaskPatternCreate,
    current_user: User = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    """
    Create a recurring task pattern.
    """
    # Verify that the task belongs to the current user
    task = session.exec(
        select(Task).where(
            Task.id == pattern_data.task_id,
            Task.user_id == current_user.id
        )
    ).first()

    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found or does not belong to user"
        )

    # Use RecurringTaskService to create the pattern
    recurring_service = RecurringTaskService(session)

    try:
        pattern = recurring_service.create_pattern(
            task_id=pattern_data.task_id,
            pattern_type=pattern_data.pattern_type,
            interval=pattern_data.interval,
            ends_on=pattern_data.ends_on,
            occurrences=pattern_data.occurrences,
            exceptions=pattern_data.exceptions
        )
        return pattern
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.get("/{user_id}/recurring/{task_id}", response_model=RecurringTaskPatternResponse)
async def get_recurring_pattern(
    user_id: str,
    task_id: int,
    current_user: User = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    """
    Get recurring pattern for a specific task.
    """
    # Verify that the task belongs to the current user
    task = session.exec(
        select(Task).where(
            Task.id == task_id,
            Task.user_id == current_user.id
        )
    ).first()

    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found or does not belong to user"
        )

    # Get the recurring pattern for the task
    pattern = session.exec(
        select(RecurringTaskPattern).where(
            RecurringTaskPattern.task_id == task_id
        )
    ).first()

    if not pattern:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Recurring pattern not found for this task"
        )

    return pattern