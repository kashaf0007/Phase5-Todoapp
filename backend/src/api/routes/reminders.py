"""
Reminder API Endpoints
"""

from typing import List, Optional
from datetime import datetime
from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel
from sqlmodel import Session, select

from ...database import get_session
from ...models import Task, User
from ..dependencies import get_current_user
from backend.services.reminder_service import ReminderService
from ...models.reminder import Reminder


router = APIRouter()


class ReminderCreate(BaseModel):
    """Request model for creating a reminder"""
    task_id: int
    scheduled_time: datetime  # time when the reminder should be sent

    class Config:
        json_schema_extra = {
            "example": {
                "task_id": 1,
                "scheduled_time": "2023-12-31T09:00:00"
            }
        }


class ReminderResponse(BaseModel):
    """Response model for reminder"""
    id: int
    task_id: int
    user_id: str
    scheduled_time: datetime
    sent: bool
    sent_at: Optional[datetime]
    created_at: datetime
    updated_at: Optional[datetime]

    class Config:
        from_attributes = True
        json_encoders = {
            datetime: lambda v: v.isoformat()
        }


@router.post("/{user_id}/reminders", response_model=ReminderResponse, status_code=status.HTTP_201_CREATED)
async def create_reminder(
    user_id: str,
    reminder_data: ReminderCreate,
    current_user: User = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    """
    Create a reminder for a task.
    """
    # Verify that the task belongs to the current user
    task = session.exec(
        select(Task).where(
            Task.id == reminder_data.task_id,
            Task.user_id == current_user.id
        )
    ).first()

    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found or does not belong to user"
        )

    # Use ReminderService to create the reminder
    reminder_service = ReminderService(session)

    try:
        reminder = reminder_service.schedule_reminder(
            task_id=reminder_data.task_id,
            user_id=current_user.id,
            scheduled_time=reminder_data.scheduled_time
        )
        return reminder
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.get("/{user_id}/reminders", response_model=List[ReminderResponse])
async def get_upcoming_reminders(
    user_id: str,
    from_time: Optional[datetime] = None,
    current_user: User = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    """
    Get all upcoming reminders for a user.
    """
    # Use ReminderService to get upcoming reminders
    reminder_service = ReminderService(session)
    reminders = reminder_service.get_upcoming_reminders(
        user_id=current_user.id,
        from_time=from_time
    )
    return reminders


@router.delete("/{user_id}/reminders/{reminder_id}", status_code=status.HTTP_204_NO_CONTENT)
async def cancel_reminder(
    user_id: str,
    reminder_id: int,
    current_user: User = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    """
    Cancel a scheduled reminder.
    """
    # Verify that the reminder belongs to the current user
    reminder = session.exec(
        select(Reminder).where(
            Reminder.id == reminder_id,
            Reminder.user_id == current_user.id
        )
    ).first()

    if not reminder:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Reminder not found or does not belong to user"
        )

    # Use ReminderService to cancel the reminder
    reminder_service = ReminderService(session)
    success = reminder_service.cancel_reminder(reminder_id)

    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Reminder not found"
        )

    return None  # 204 No Content


@router.post("/{user_id}/reminders/test", status_code=status.HTTP_200_OK)
async def test_reminder(
    user_id: str,
    reminder_data: ReminderCreate,
    current_user: User = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    """
    Test reminder functionality by creating a reminder for testing purposes.
    """
    # Verify that the task belongs to the current user
    task = session.exec(
        select(Task).where(
            Task.id == reminder_data.task_id,
            Task.user_id == current_user.id
        )
    ).first()

    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found or does not belong to user"
        )

    # Use ReminderService to create the test reminder
    reminder_service = ReminderService(session)

    try:
        reminder = reminder_service.schedule_reminder(
            task_id=reminder_data.task_id,
            user_id=current_user.id,
            scheduled_time=reminder_data.scheduled_time
        )
        return {"message": f"Test reminder scheduled for {reminder.scheduled_time}"}
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))