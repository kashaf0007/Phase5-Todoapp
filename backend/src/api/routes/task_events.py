"""
Task Event API Endpoints
"""

from typing import List, Optional
from datetime import datetime
from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel
from sqlmodel import Session, select

from ...database import get_session
from ...models import Task, User
from ..dependencies import get_current_user
from ...models.task_event import TaskEvent


router = APIRouter()


class TaskEventCreate(BaseModel):
    """Request model for creating a task event"""
    event_type: str  # e.g., "created", "updated", "completed", "deleted"
    task_id: int
    task_data: str  # JSON string of task data

    class Config:
        json_schema_extra = {
            "example": {
                "event_type": "completed",
                "task_id": 1,
                "task_data": '{"id": 1, "title": "Sample Task", "completed": true}'
            }
        }


class TaskEventResponse(BaseModel):
    """Response model for task event"""
    id: int
    event_type: str
    task_id: int
    task_data: str
    user_id: str
    created_at: datetime

    class Config:
        from_attributes = True
        json_encoders = {
            datetime: lambda v: v.isoformat()
        }


@router.post("/{user_id}/task_events", response_model=TaskEventResponse, status_code=status.HTTP_201_CREATED)
async def create_task_event(
    user_id: str,
    event_data: TaskEventCreate,
    current_user: User = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    """
    Create a task event.
    """
    # Verify that the task belongs to the current user
    task = session.exec(
        select(Task).where(
            Task.id == event_data.task_id,
            Task.user_id == current_user.id
        )
    ).first()

    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found or does not belong to user"
        )

    # Create the task event
    task_event = TaskEvent(
        event_type=event_data.event_type,
        task_id=event_data.task_id,
        task_data=event_data.task_data,
        user_id=current_user.id
    )

    session.add(task_event)
    session.commit()
    session.refresh(task_event)

    return task_event


@router.get("/{user_id}/task_events", response_model=List[TaskEventResponse])
async def get_task_events(
    user_id: str,
    current_user: User = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    """
    Get all task events for a user.
    """
    statement = select(TaskEvent).where(TaskEvent.user_id == current_user.id)
    task_events = session.exec(statement).all()
    return task_events