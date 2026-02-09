from contextlib import asynccontextmanager
from fastapi import FastAPI, Depends, HTTPException, Body
from fastapi.middleware.cors import CORSMiddleware
from sqlmodel import Session, select
import os
from typing import List, Optional
from datetime import datetime

from backend.database.connection import engine
from backend.database.init_db import create_db_and_tables
from backend.database.deps import get_session
from backend.src.models.task import Task
# Temporarily commented out to avoid conflicts with src/main.py
# from backend.src.models.recurring_task import RecurringTaskPattern
# from backend.src.models.reminder import Reminder
# from backend.src.models.tag import Tag
# from backend.src.models.task_event import TaskEvent
from backend.app.services.task_service import TaskService


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Initialize database tables
    create_db_and_tables()
    yield


app = FastAPI(lifespan=lifespan)

# Configure CORS to allow frontend domain
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:3001", "https://todo-app-frontend.vercel.app", "http://localhost:8000"],  # Allow both frontend and backend domains
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
    # Additional origins can be added as needed
)


@app.get("/")
def read_root():
    return {"message": "Welcome to the Todo API with Neon PostgreSQL"}


@app.post("/tasks/", response_model=Task)
def create_task(
    user_id: str = Body(..., embed=True),
    title: str = Body(..., embed=True),
    description: Optional[str] = Body(None, embed=True),
    session: Session = Depends(get_session)
):
    """
    Create a new task.
    """
    try:
        task = TaskService.create_task(
            session=session,
            user_id=user_id,
            title=title,
            description=description
        )
        return task
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/tasks/{user_id}", response_model=List[Task])
def get_tasks_for_user(
    user_id: str,
    session: Session = Depends(get_session)
):
    """
    Get all tasks for a specific user.
    """
    try:
        tasks = TaskService.get_tasks_for_user(
            session=session,
            user_id=user_id
        )
        return tasks
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.put("/tasks/{task_id}", response_model=Task)
def update_task(
    task_id: int,
    user_id: str = Body(..., embed=True),
    title: Optional[str] = Body(None, embed=True),
    description: Optional[str] = Body(None, embed=True),
    completed: Optional[bool] = Body(None, embed=True),
    session: Session = Depends(get_session)
):
    """
    Update an existing task.
    """
    try:
        task = TaskService.update_task(
            session=session,
            task_id=task_id,
            user_id=user_id,
            title=title,
            description=description,
            completed=completed
        )
        return task
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.delete("/tasks/{task_id}")
def delete_task(
    task_id: int,
    user_id: str,
    session: Session = Depends(get_session)
):
    """
    Delete a task.
    """
    try:
        success = TaskService.delete_task(
            session=session,
            task_id=task_id,
            user_id=user_id
        )
        if success:
            return {"message": "Task deleted successfully"}
        else:
            raise HTTPException(status_code=404, detail="Task not found")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.patch("/tasks/{task_id}/complete", response_model=Task)
def toggle_task_completion(
    task_id: int,
    user_id: str,
    session: Session = Depends(get_session)
):
    """
    Toggle task completion status.
    """
    try:
        task = TaskService.toggle_task_completion(
            session=session,
            task_id=task_id,
            user_id=user_id
        )
        return task
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# API routes that match frontend expectations: /api/{user_id}/tasks
@app.get("/api/{user_id}/tasks", response_model=List[Task])
def get_tasks_api_format(
    user_id: str,
    session: Session = Depends(get_session)
):
    """
    Get all tasks for a specific user (API format expected by frontend).
    """
    try:
        tasks = TaskService.get_tasks_for_user(
            session=session,
            user_id=user_id
        )
        return tasks
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/{user_id}/tasks", response_model=Task)
def create_task_api_format(
    user_id: str,
    title: str = Body(..., embed=True),
    description: Optional[str] = Body(None, embed=True),
    session: Session = Depends(get_session)
):
    """
    Create a new task (API format expected by frontend).
    """
    try:
        task = TaskService.create_task(
            session=session,
            user_id=user_id,
            title=title,
            description=description
        )
        return task
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/{user_id}/tasks/{task_id}", response_model=Task)
def get_task_api_format(
    user_id: str,
    task_id: int,
    session: Session = Depends(get_session)
):
    """
    Get a specific task (API format expected by frontend).
    """
    try:
        # Verify that the task belongs to the user
        task = session.get(Task, task_id)
        if not task or task.user_id != user_id:
            raise HTTPException(status_code=404, detail="Task not found")
        return task
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.put("/api/{user_id}/tasks/{task_id}", response_model=Task)
def update_task_api_format(
    user_id: str,
    task_id: int,
    title: Optional[str] = Body(None, embed=True),
    description: Optional[str] = Body(None, embed=True),
    completed: Optional[bool] = Body(None, embed=True),
    session: Session = Depends(get_session)
):
    """
    Update an existing task (API format expected by frontend).
    """
    try:
        task = TaskService.update_task(
            session=session,
            task_id=task_id,
            user_id=user_id,
            title=title,
            description=description,
            completed=completed
        )
        return task
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.delete("/api/{user_id}/tasks/{task_id}")
def delete_task_api_format(
    user_id: str,
    task_id: int,
    session: Session = Depends(get_session)
):
    """
    Delete a task (API format expected by frontend).
    """
    try:
        success = TaskService.delete_task(
            session=session,
            task_id=task_id,
            user_id=user_id
        )
        if success:
            return {"message": "Task deleted successfully"}
        else:
            raise HTTPException(status_code=404, detail="Task not found")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.patch("/api/{user_id}/tasks/{task_id}/complete", response_model=Task)
def toggle_task_completion_api_format(
    user_id: str,
    task_id: int,
    session: Session = Depends(get_session)
):
    """
    Toggle task completion status (API format expected by frontend).
    """
    try:
        task = TaskService.toggle_task_completion(
            session=session,
            task_id=task_id,
            user_id=user_id
        )
        return task
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/{user_id}/tasks/search", response_model=List[Task])
def search_tasks_api_format(
    user_id: str,
    search_term: str,
    session: Session = Depends(get_session)
):
    """
    Search tasks for a specific user (API format expected by frontend).
    """
    try:
        # For now, we'll return all tasks for the user since the TaskService doesn't have search functionality
        # In a real implementation, you would add search capabilities to TaskService
        tasks = TaskService.get_tasks_for_user(
            session=session,
            user_id=user_id
        )
        # Filter tasks based on search term (basic client-side filtering)
        filtered_tasks = [
            task for task in tasks
            if search_term.lower() in task.title.lower() or 
            (task.description and search_term.lower() in task.description.lower())
        ]
        return filtered_tasks
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# API routes for RecurringTaskPattern
@app.get("/api/" \
"\]{user_id}/recurring_task_patterns", response_model=List[RecurringTaskPattern])
def get_recurring_task_patterns_api_format(
    user_id: str,
    session: Session = Depends(get_session)
):
    """
    Get all recurring task patterns for a specific user.
    """
    try:
        # For now, returning all recurring task patterns associated with tasks owned by the user
        statement = select(RecurringTaskPattern).join(Task, RecurringTaskPattern.task_id == Task.id).where(Task.user_id == user_id)
        recurring_patterns = session.exec(statement).all()
        return recurring_patterns
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/{user_id}/recurring_task_patterns", response_model=RecurringTaskPattern)
def create_recurring_task_pattern_api_format(
    user_id: str,
    pattern_type: str = Body(..., embed=True),
    interval: int = Body(default=1, embed=True),
    ends_on: Optional[datetime] = Body(None, embed=True),
    occurrences: Optional[int] = Body(None, embed=True),
    exceptions: Optional[str] = Body(None, embed=True),
    task_id: int = Body(..., embed=True),
    session: Session = Depends(get_session)
):
    """
    Create a new recurring task pattern.
    """
    from datetime import datetime
    from sqlmodel import select
    try:
        # Verify that the task belongs to the user
        task = session.get(Task, task_id)
        if not task or task.user_id != user_id:
            raise HTTPException(status_code=404, detail="Task not found or does not belong to user")
        
        # Create the recurring task pattern
        recurring_pattern = RecurringTaskPattern(
            task_id=task_id,
            pattern_type=pattern_type,
            interval=interval,
            ends_on=ends_on,
            occurrences=occurrences,
            exceptions=exceptions
        )
        session.add(recurring_pattern)
        session.commit()
        session.refresh(recurring_pattern)
        return recurring_pattern
    except Exception as e:
        session.rollback()
        raise HTTPException(status_code=500, detail=str(e))


# API routes for Reminders
@app.get("/api/{user_id}/reminders", response_model=List[Reminder])
def get_reminders_api_format(
    user_id: str,
    session: Session = Depends(get_session)
):
    """
    Get all reminders for a specific user.
    """
    try:
        statement = select(Reminder).where(Reminder.user_id == user_id)
        reminders = session.exec(statement).all()
        return reminders
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/{user_id}/reminders", response_model=Reminder)
def create_reminder_api_format(
    user_id: str,
    task_id: int = Body(..., embed=True),
    scheduled_time: datetime = Body(..., embed=True),
    session: Session = Depends(get_session)
):
    """
    Create a new reminder.
    """
    from datetime import datetime
    from sqlmodel import select
    try:
        # Verify that the task belongs to the user
        task = session.get(Task, task_id)
        if not task or task.user_id != user_id:
            raise HTTPException(status_code=404, detail="Task not found or does not belong to user")
        
        # Create the reminder
        reminder = Reminder(
            task_id=task_id,
            user_id=user_id,
            scheduled_time=scheduled_time
        )
        session.add(reminder)
        session.commit()
        session.refresh(reminder)
        return reminder
    except Exception as e:
        session.rollback()
        raise HTTPException(status_code=500, detail=str(e))


# API routes for Tags
@app.get("/api/{user_id}/tags", response_model=List[Tag])
def get_tags_api_format(
    user_id: str,
    session: Session = Depends(get_session)
):
    """
    Get all tags for a specific user.
    """
    try:
        statement = select(Tag).where(Tag.user_id == user_id)
        tags = session.exec(statement).all()
        return tags
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/{user_id}/tags", response_model=Tag)
def create_tag_api_format(
    user_id: str,
    name: str = Body(..., embed=True),
    color: Optional[str] = Body(None, embed=True),
    session: Session = Depends(get_session)
):
    """
    Create a new tag.
    """
    try:
        # Create the tag
        tag = Tag(
            name=name,
            color=color,
            user_id=user_id
        )
        session.add(tag)
        session.commit()
        session.refresh(tag)
        return tag
    except Exception as e:
        session.rollback()
        raise HTTPException(status_code=500, detail=str(e))


# API routes for TaskEvents
@app.get("/api/{user_id}/task_events", response_model=List[TaskEvent])
def get_task_events_api_format(
    user_id: str,
    session: Session = Depends(get_session)
):
    """
    Get all task events for a specific user.
    """
    try:
        statement = select(TaskEvent).where(TaskEvent.user_id == user_id)
        task_events = session.exec(statement).all()
        return task_events
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/{user_id}/task_events", response_model=TaskEvent)
def create_task_event_api_format(
    user_id: str,
    event_type: str = Body(..., embed=True),
    task_id: int = Body(..., embed=True),
    task_data: str = Body(..., embed=True),
    session: Session = Depends(get_session)
):
    """
    Create a new task event.
    """
    from datetime import datetime
    try:
        # Verify that the task belongs to the user
        task = session.get(Task, task_id)
        if not task or task.user_id != user_id:
            raise HTTPException(status_code=404, detail="Task not found or does not belong to user")
        
        # Create the task event
        task_event = TaskEvent(
            event_type=event_type,
            task_id=task_id,
            task_data=task_data,
            user_id=user_id
        )
        session.add(task_event)
        session.commit()
        session.refresh(task_event)
        return task_event
    except Exception as e:
        session.rollback()
        raise HTTPException(status_code=500, detail=str(e))