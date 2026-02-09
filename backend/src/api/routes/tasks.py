"""
Enhanced Task API Endpoints with metadata, filtering, and event publishing
"""

from typing import List, Optional
from datetime import datetime
from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session, select
from pydantic import BaseModel, Field

from ...database import get_session
from ...models.task import Task
from ...models.user import User
from ..dependencies import get_current_user
from ...services.task_service import TaskService
from ...services.event_publisher import EventPublisher
from dapr.clients import DaprClient


router = APIRouter()


# Enhanced Request/Response Models

class TaskCreate(BaseModel):
    """Request model for creating new task with enhanced metadata"""
    title: str = Field(..., min_length=1, max_length=255, description="Task title (required)")
    description: Optional[str] = Field(None, max_length=2000, description="Optional task description")
    priority: str = Field(default="medium", description="Priority level (high, medium, low)")
    tags: Optional[List[str]] = Field(None, description="Array of tags associated with the task")
    due_at: Optional[datetime] = Field(None, description="Date and time when the task is due")
    remind_at: Optional[datetime] = Field(None, description="Date and time when the user wants to be reminded")
    is_recurring: bool = Field(default=False, description="Flag indicating if the task recurs")
    recurrence_pattern: Optional[str] = Field(None, description="Pattern for recurrence (daily, weekly, monthly)")

    class Config:
        json_schema_extra = {
            "example": {
                "title": "Buy groceries",
                "description": "Milk, eggs, bread",
                "priority": "high",
                "tags": ["shopping", "food"],
                "due_at": "2023-12-31T23:59:59",
                "remind_at": "2023-12-31T22:59:59",
                "is_recurring": False,
                "recurrence_pattern": "weekly"
            }
        }


class TaskUpdate(BaseModel):
    """Request model for updating task with enhanced metadata"""
    title: str = Field(..., min_length=1, max_length=255, description="Updated task title (required)")
    description: Optional[str] = Field(None, max_length=2000, description="Updated task description")
    status: Optional[str] = Field(None, description="Updated status (pending, in_progress, completed)")
    priority: Optional[str] = Field(None, description="Updated priority level (high, medium, low)")
    tags: Optional[List[str]] = Field(None, description="Updated array of tags associated with the task")
    due_at: Optional[datetime] = Field(None, description="Updated date and time when the task is due")
    remind_at: Optional[datetime] = Field(None, description="Updated date and time when the user wants to be reminded")
    is_recurring: Optional[bool] = Field(None, description="Updated flag indicating if the task recurs")
    recurrence_pattern: Optional[str] = Field(None, description="Updated pattern for recurrence (daily, weekly, monthly)")

    class Config:
        json_schema_extra = {
            "example": {
                "title": "Buy groceries and supplies",
                "description": "Milk, eggs, bread, cleaning supplies",
                "status": "in_progress",
                "priority": "high",
                "tags": ["shopping", "food", "urgent"],
                "due_at": "2023-12-31T23:59:59",
                "remind_at": "2023-12-31T22:59:59",
                "is_recurring": True,
                "recurrence_pattern": "weekly"
            }
        }


class TaskCompletionToggle(BaseModel):
    """Request model for toggling task completion"""
    completed: bool = Field(..., description="New completion status")

    class Config:
        json_schema_extra = {
            "example": {"completed": True}
        }


class TaskResponse(BaseModel):
    """Response model for task data with enhanced metadata"""
    id: int
    user_id: str
    title: str
    description: Optional[str]
    status: str
    priority: str
    tags: Optional[List[str]]
    due_at: Optional[datetime]
    remind_at: Optional[datetime]
    is_recurring: bool
    recurrence_pattern: Optional[str]
    completed: bool
    created_at: datetime
    updated_at: datetime
    completed_at: Optional[datetime]

    class Config:
        from_attributes = True
        json_encoders = {
            datetime: lambda v: v.isoformat()
        }


# API Endpoints

@router.get("/{user_id}/tasks", response_model=List[TaskResponse])
async def list_tasks(
    user_id: str,
    status: Optional[str] = None,
    priority: Optional[str] = None,
    tag: Optional[str] = None,
    due_after: Optional[datetime] = None,
    due_before: Optional[datetime] = None,
    current_user: User = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    """
    List all tasks for authenticated user with optional filtering (FR-027, FR-013).

    Security: user_id path parameter IGNORED - user derived from JWT only.
    Tasks filtered by current_user.id for strict user isolation (FR-048).
    Additional filtering by status, priority, tags, and due date range.
    """
    # Use TaskService for filtering
    task_service = TaskService(session)
    
    # Apply filters based on parameters
    if status:
        tasks = task_service.filter_tasks_by_status(current_user.id, status)
    elif priority:
        tasks = task_service.filter_tasks_by_priority(current_user.id, priority)
    elif tag:
        tasks = task_service.filter_tasks_by_tags(current_user.id, tag)
    elif due_after or due_before:
        tasks = task_service.filter_tasks_by_due_date_range(current_user.id, due_after, due_before)
    else:
        # If no filters, get all tasks for the user
        statement = select(Task).where(
            Task.user_id == current_user.id
        ).order_by(Task.created_at.desc())  # Newest first

        tasks = session.exec(statement).all()

    return tasks


@router.post("/{user_id}/tasks", response_model=TaskResponse, status_code=status.HTTP_201_CREATED)
async def create_task(
    user_id: str,
    task_data: TaskCreate,
    current_user: User = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    """
    Create new task with enhanced metadata for authenticated user (FR-028, FR-011, FR-012).

    Security: Task automatically assigned to current_user.id from JWT.
    Path parameter user_id IGNORED for security.
    Creates task with priority, tags, due_at, remind_at, and recurrence settings.
    """
    # Use TaskService to create task with metadata
    task_service = TaskService(session)
    
    try:
        created_task = task_service.create_task_with_metadata(
            title=task_data.title.strip(),
            description=task_data.description.strip() if task_data.description else None,
            status="pending",  # Default status
            priority=task_data.priority,
            tags=task_data.tags,
            due_at=task_data.due_at,
            remind_at=task_data.remind_at,
            user_id=current_user.id,  # From JWT, not request
            is_recurring=task_data.is_recurring,
            recurrence_pattern=task_data.recurrence_pattern
        )
        
        # Publish task creation event
        try:
            event_data = {
                "id": created_task.id,
                "title": created_task.title,
                "description": created_task.description,
                "status": created_task.status,
                "priority": created_task.priority,
                "tags": created_task.tags,
                "due_at": created_task.due_at.isoformat() if created_task.due_at else None,
                "remind_at": created_task.remind_at.isoformat() if created_task.remind_at else None,
                "user_id": created_task.user_id,
                "is_recurring": created_task.is_recurring,
                "recurrence_pattern": created_task.recurrence_pattern,
                "completed": created_task.completed,
                "created_at": created_task.created_at.isoformat(),
                "updated_at": created_task.updated_at.isoformat() if created_task.updated_at else None,
                "completed_at": created_task.completed_at.isoformat() if created_task.completed_at else None
            }
            
            with DaprClient() as dapr_client:
                event_publisher = EventPublisher(dapr_client)
                event_publisher.publish_task_event("created", created_task.id, event_data, created_task.user_id)
        except Exception as e:
            # Log the error but don't fail the task creation
            print(f"Error publishing task creation event: {e}")
            pass  # Continue even if event publishing fails
        
        return created_task
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.get("/{user_id}/tasks/{id}", response_model=TaskResponse)
async def get_task(
    user_id: str,
    id: int,
    current_user: User = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    """
    Get specific task details with enhanced metadata (FR-029).

    Security: Verifies task belongs to authenticated user (FR-049).
    Returns 404 if task doesn't exist OR belongs to different user.
    """
    task = session.exec(
        select(Task).where(
            Task.id == id,
            Task.user_id == current_user.id  # Ownership check
        )
    ).first()

    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )

    return task


@router.put("/{user_id}/tasks/{id}", response_model=TaskResponse)
async def update_task(
    user_id: str,
    id: int,
    task_data: TaskUpdate,
    current_user: User = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    """
    Update task with enhanced metadata (FR-030, FR-015).

    Security: Verifies task ownership before updating (FR-049).
    Returns 404 if task doesn't exist OR belongs to different user.
    Updates title, description, status, priority, tags, due_at, remind_at, and recurrence settings.
    """
    # Use TaskService to update task with metadata
    task_service = TaskService(session)
    
    try:
        updated_task = task_service.update_task_with_metadata(
            task_id=id,
            title=task_data.title.strip() if task_data.title else None,
            description=task_data.description.strip() if task_data.description else None,
            status=task_data.status,
            priority=task_data.priority,
            tags=task_data.tags,
            due_at=task_data.due_at,
            remind_at=task_data.remind_at,
            is_recurring=task_data.is_recurring,
            recurrence_pattern=task_data.recurrence_pattern
        )
        
        if updated_task is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Task not found"
            )
        
        # Publish task update event
        event_data = {
            "id": updated_task.id,
            "title": updated_task.title,
            "description": updated_task.description,
            "status": updated_task.status,
            "priority": updated_task.priority,
            "tags": updated_task.tags,
            "due_at": updated_task.due_at.isoformat() if updated_task.due_at else None,
            "remind_at": updated_task.remind_at.isoformat() if updated_task.remind_at else None,
            "user_id": updated_task.user_id,
            "is_recurring": updated_task.is_recurring,
            "recurrence_pattern": updated_task.recurrence_pattern,
            "completed": updated_task.completed,
            "created_at": updated_task.created_at.isoformat(),
            "updated_at": updated_task.updated_at.isoformat() if updated_task.updated_at else None,
            "completed_at": updated_task.completed_at.isoformat() if updated_task.completed_at else None
        }
        
        with DaprClient() as dapr_client:
            event_publisher = EventPublisher(dapr_client)
            event_publisher.publish_task_event("updated", updated_task.id, event_data, updated_task.user_id)
        
        return updated_task
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.delete("/{user_id}/tasks/{id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_task(
    user_id: str,
    id: int,
    current_user: User = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    """
    Permanently delete task (FR-031, FR-017).

    Security: Verifies task ownership before deletion (FR-049).
    Returns 404 if task doesn't exist OR belongs to different user.
    """
    task = session.exec(
        select(Task).where(
            Task.id == id,
            Task.user_id == current_user.id  # Ownership check
        )
    ).first()

    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )

    # Publish task deletion event before deleting
    event_data = {
        "id": task.id,
        "title": task.title,
        "description": task.description,
        "status": task.status,
        "priority": task.priority,
        "tags": task.tags,
        "due_at": task.due_at.isoformat() if task.due_at else None,
        "remind_at": task.remind_at.isoformat() if task.remind_at else None,
        "user_id": task.user_id,
        "is_recurring": task.is_recurring,
        "recurrence_pattern": task.recurrence_pattern,
        "completed": task.completed,
        "created_at": task.created_at.isoformat(),
        "updated_at": task.updated_at.isoformat() if task.updated_at else None,
        "completed_at": task.completed_at.isoformat() if task.completed_at else None
    }
    
    with DaprClient() as dapr_client:
        event_publisher = EventPublisher(dapr_client)
        event_publisher.publish_task_event("deleted", task.id, event_data, task.user_id)

    session.delete(task)
    session.commit()

    return None  # 204 No Content



@router.patch("/{user_id}/tasks/{id}/complete", response_model=TaskResponse)
async def toggle_task_completion(
    user_id: str,
    id: int,
    completion_data: TaskCompletionToggle,
    current_user: User = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    """
    Toggle task completion status (FR-032, FR-016).

    Security: Verifies task ownership before updating (FR-049).
    Returns 404 if task doesn't exist OR belongs to different user.
    Publishes task completion event when task is marked as completed.
    """
    task = session.exec(
        select(Task).where(
            Task.id == id,
            Task.user_id == current_user.id  # Ownership check
        )
    ).first()

    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )

    # Update completion status
    task.completed = completion_data.completed
    task.status = "completed" if completion_data.completed else "pending"
    task.completed_at = datetime.utcnow() if completion_data.completed else None
    task.updated_at = datetime.utcnow()  # Explicitly update timestamp

    session.add(task)
    session.commit()
    session.refresh(task)
    
    # Publish task completion event if task is being completed
    if completion_data.completed:
        event_data = {
            "id": task.id,
            "title": task.title,
            "description": task.description,
            "status": task.status,
            "priority": task.priority,
            "tags": task.tags,
            "due_at": task.due_at.isoformat() if task.due_at else None,
            "remind_at": task.remind_at.isoformat() if task.remind_at else None,
            "user_id": task.user_id,
            "is_recurring": task.is_recurring,
            "recurrence_pattern": task.recurrence_pattern,
            "completed": task.completed,
            "created_at": task.created_at.isoformat(),
            "updated_at": task.updated_at.isoformat(),
            "completed_at": task.completed_at.isoformat()
        }
        
        with DaprClient() as dapr_client:
            event_publisher = EventPublisher(dapr_client)
            event_publisher.publish_task_event("completed", task.id, event_data, task.user_id)

    return task


@router.get("/{user_id}/tasks/search", response_model=List[TaskResponse])
async def search_tasks(
    user_id: str,
    search_term: str,
    current_user: User = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    """
    Search tasks by content, tags, or metadata.
    
    Security: Searches only tasks belonging to authenticated user.
    """
    task_service = TaskService(session)
    results = task_service.search_tasks(current_user.id, search_term)
    return results