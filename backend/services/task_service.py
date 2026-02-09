"""
TaskService for the event-driven task management system.
Handles business logic for tasks with enhanced metadata capabilities.
"""
from sqlalchemy.orm import Session
from sqlalchemy import and_, or_, func
from typing import List, Optional
from datetime import datetime

from ..src.models.task import Task
from ..src.models.recurring_task import RecurringTaskPattern
from ..src.models.reminder import Reminder
from ..src.models.tag import Tag
from ..src.models.task_event import TaskEvent


class TaskService:
    """
    Service class for handling task-related business logic.
    """
    
    def __init__(self, db_session: Session):
        self.db = db_session

    def create_task_with_metadata(
        self,
        title: str,
        description: Optional[str] = None,
        status: str = "pending",
        priority: str = "medium",
        tags: Optional[List[str]] = None,
        due_at: Optional[datetime] = None,
        remind_at: Optional[datetime] = None,
        user_id: str = "",
        is_recurring: bool = False,
        recurrence_pattern: Optional[str] = None
    ) -> Task:
        """
        Create a task with enhanced metadata.
        
        Args:
            title: Title of the task
            description: Detailed description of the task
            status: Status of the task (pending, in_progress, completed)
            priority: Priority level (high, medium, low)
            tags: Array of tags associated with the task
            due_at: Date and time when the task is due
            remind_at: Date and time when the user wants to be reminded
            user_id: Identifier of the user who owns the task
            is_recurring: Flag indicating if the task recurs
            recurrence_pattern: Pattern for recurrence (daily, weekly, monthly)
            
        Returns:
            Created Task object
        """
        # Validate inputs
        if not title or len(title) > 255:
            raise ValueError("Title is required and must be 255 characters or less")
        
        if priority not in ["high", "medium", "low"]:
            raise ValueError("Priority must be one of 'high', 'medium', 'low'")
        
        if status not in ["pending", "in_progress", "completed"]:
            raise ValueError("Status must be one of 'pending', 'in_progress', 'completed'")
        
        if is_recurring and not recurrence_pattern:
            raise ValueError("Recurrence pattern is required for recurring tasks")
        
        if recurrence_pattern and recurrence_pattern not in ["daily", "weekly", "monthly"]:
            raise ValueError("Recurrence pattern must be one of 'daily', 'weekly', 'monthly'")
        
        if remind_at and remind_at <= datetime.utcnow():
            raise ValueError("Reminder time must be in the future")
        
        if due_at and due_at <= datetime.utcnow():
            raise ValueError("Due date must be in the future")
        
        if remind_at and due_at and remind_at >= due_at:
            raise ValueError("Reminder time must be before due date")
        
        if not user_id:
            raise ValueError("User ID is required")
        
        # Handle tags as JSON string
        tags_json = None
        if tags is not None:
            import json
            tags_json = json.dumps(tags)
        
        # Create the task
        task = Task(
            title=title,
            description=description,
            status=status,
            priority=priority,
            tags=tags_json,
            due_at=due_at,
            remind_at=remind_at,
            user_id=user_id,
            is_recurring=is_recurring,
            recurrence_pattern=recurrence_pattern
        )
        
        self.db.add(task)
        self.db.commit()
        self.db.refresh(task)
        
        return task

    def update_task_with_metadata(
        self,
        task_id: int,
        title: Optional[str] = None,
        description: Optional[str] = None,
        status: Optional[str] = None,
        priority: Optional[str] = None,
        tags: Optional[List[str]] = None,
        due_at: Optional[datetime] = None,
        remind_at: Optional[datetime] = None,
        is_recurring: Optional[bool] = None,
        recurrence_pattern: Optional[str] = None
    ) -> Optional[Task]:
        """
        Update a task with enhanced metadata.
        
        Args:
            task_id: ID of the task to update
            title: Updated title of the task
            description: Updated description of the task
            status: Updated status of the task
            priority: Updated priority level
            tags: Updated array of tags associated with the task
            due_at: Updated date and time when the task is due
            remind_at: Updated date and time when the user wants to be reminded
            is_recurring: Updated flag indicating if the task recurs
            recurrence_pattern: Updated pattern for recurrence
            
        Returns:
            Updated Task object or None if not found
        """
        task = self.db.query(Task).filter(Task.id == task_id).first()
        if not task:
            return None
        
        # Validate inputs if provided
        if title is not None:
            if not title or len(title) > 255:
                raise ValueError("Title is required and must be 255 characters or less")
            task.title = title
        
        if priority is not None:
            if priority not in ["high", "medium", "low"]:
                raise ValueError("Priority must be one of 'high', 'medium', 'low'")
            task.priority = priority
        
        if status is not None:
            if status not in ["pending", "in_progress", "completed"]:
                raise ValueError("Status must be one of 'pending', 'in_progress', 'completed'")
            task.status = status
        
        if is_recurring is not None:
            if is_recurring and not recurrence_pattern:
                raise ValueError("Recurrence pattern is required for recurring tasks")
            task.is_recurring = is_recurring
        
        if recurrence_pattern is not None:
            if recurrence_pattern not in ["daily", "weekly", "monthly"]:
                raise ValueError("Recurrence pattern must be one of 'daily', 'weekly', 'monthly'")
            task.recurrence_pattern = recurrence_pattern
        
        if remind_at is not None:
            if remind_at <= datetime.utcnow():
                raise ValueError("Reminder time must be in the future")
            if task.due_at and remind_at >= task.due_at:
                raise ValueError("Reminder time must be before due date")
            task.remind_at = remind_at
        
        if due_at is not None:
            if due_at <= datetime.utcnow():
                raise ValueError("Due date must be in the future")
            if task.remind_at and task.remind_at >= due_at:
                raise ValueError("Reminder time must be before due date")
            task.due_at = due_at
        
        if tags is not None:
            task.tags = tags
        
        if description is not None:
            task.description = description
        
        # Update the updated_at field using SQLAlchemy's func.now()
        task.updated_at = datetime.utcnow()
        
        self.db.commit()
        self.db.refresh(task)
        
        return task

    def filter_tasks_by_priority(self, user_id: str, priority: str) -> List[Task]:
        """Filter tasks by priority."""
        if priority not in ["high", "medium", "low"]:
            raise ValueError("Priority must be one of 'high', 'medium', 'low'")
        
        return self.db.query(Task).filter(
            and_(Task.user_id == user_id, Task.priority == priority)
        ).all()

    def filter_tasks_by_status(self, user_id: str, status: str) -> List[Task]:
        """Filter tasks by status."""
        if status not in ["pending", "in_progress", "completed"]:
            raise ValueError("Status must be one of 'pending', 'in_progress', 'completed'")
        
        return self.db.query(Task).filter(
            and_(Task.user_id == user_id, Task.status == status)
        ).all()

    def filter_tasks_by_tags(self, user_id: str, tag: str) -> List[Task]:
        """Filter tasks by a specific tag."""
        # Query tasks where the tags JSON string contains the specified tag
        return self.db.query(Task).filter(
            and_(
                Task.user_id == user_id,
                Task.tags.like(f'%{tag}%')  # Simple text search in the JSON string
            )
        ).all()

    def filter_tasks_by_due_date_range(
        self, 
        user_id: str, 
        start_date: Optional[datetime] = None, 
        end_date: Optional[datetime] = None
    ) -> List[Task]:
        """Filter tasks by due date range."""
        query = self.db.query(Task).filter(Task.user_id == user_id)
        
        if start_date:
            query = query.filter(Task.due_at >= start_date)
        
        if end_date:
            query = query.filter(Task.due_at <= end_date)
        
        return query.all()

    def sort_tasks_by_due_date(self, user_id: str, ascending: bool = True) -> List[Task]:
        """Sort tasks by due date."""
        if ascending:
            return self.db.query(Task).filter(Task.user_id == user_id).order_by(Task.due_at.asc()).all()
        else:
            return self.db.query(Task).filter(Task.user_id == user_id).order_by(Task.due_at.desc()).all()

    def sort_tasks_by_priority(self, user_id: str) -> List[Task]:
        """Sort tasks by priority (high, medium, low)."""
        priority_order = {"high": 1, "medium": 2, "low": 3}
        
        return self.db.query(Task).filter(Task.user_id == user_id)\
            .order_by(func.array_position(priority_order.values(), Task.priority)).all()

    def sort_tasks_alphabetically(self, user_id: str, ascending: bool = True) -> List[Task]:
        """Sort tasks alphabetically by title."""
        if ascending:
            return self.db.query(Task).filter(Task.user_id == user_id).order_by(Task.title.asc()).all()
        else:
            return self.db.query(Task).filter(Task.user_id == user_id).order_by(Task.title.desc()).all()

    def implement_multi_criteria_sorting(self, user_id: str, sort_criteria: List[tuple]) -> List[Task]:
        """
        Implement multi-criteria sorting.
        
        Args:
            user_id: ID of the user whose tasks to sort
            sort_criteria: List of tuples (field, direction) where direction is 'asc' or 'desc'
            
        Returns:
            List of tasks sorted by multiple criteria
        """
        query = self.db.query(Task).filter(Task.user_id == user_id)
        
        for field, direction in sort_criteria:
            if field == "due_date":
                if direction == "asc":
                    query = query.order_by(Task.due_at.asc())
                else:
                    query = query.order_by(Task.due_at.desc())
            elif field == "priority":
                priority_order = {"high": 1, "medium": 2, "low": 3}
                if direction == "asc":
                    query = query.order_by(func.array_position(priority_order.values(), Task.priority))
                else:
                    # For descending, reverse the order
                    query = query.order_by(func.array_position(priority_order.values(), Task.priority).desc())
            elif field == "alphabetical":
                if direction == "asc":
                    query = query.order_by(Task.title.asc())
                else:
                    query = query.order_by(Task.title.desc())
        
        return query.all()

    def filter_tasks_by_priority(self, user_id: str, priority: str) -> List[Task]:
        """Filter tasks by priority."""
        if priority not in ["high", "medium", "low"]:
            raise ValueError("Priority must be one of 'high', 'medium', 'low'")
        
        return self.db.query(Task).filter(
            and_(Task.user_id == user_id, Task.priority == priority)
        ).all()

    def filter_tasks_by_status(self, user_id: str, status: str) -> List[Task]:
        """Filter tasks by status."""
        if status not in ["pending", "in_progress", "completed"]:
            raise ValueError("Status must be one of 'pending', 'in_progress', 'completed'")
        
        return self.db.query(Task).filter(
            and_(Task.user_id == user_id, Task.status == status)
        ).all()

    def filter_tasks_by_tags(self, user_id: str, tag: str) -> List[Task]:
        """Filter tasks by a specific tag."""
        # Query tasks where the tags JSON string contains the specified tag
        return self.db.query(Task).filter(
            and_(
                Task.user_id == user_id,
                Task.tags.like(f'%{tag}%')  # Simple text search in the JSON string
            )
        ).all()

    def filter_tasks_by_due_date_range(
        self, 
        user_id: str, 
        start_date: Optional[datetime] = None, 
        end_date: Optional[datetime] = None
    ) -> List[Task]:
        """Filter tasks by due date range."""
        query = self.db.query(Task).filter(Task.user_id == user_id)
        
        if start_date:
            query = query.filter(Task.due_at >= start_date)
        
        if end_date:
            query = query.filter(Task.due_at <= end_date)
        
        return query.all()

    def sort_tasks_by_due_date(self, user_id: str, ascending: bool = True) -> List[Task]:
        """Sort tasks by due date."""
        if ascending:
            return self.db.query(Task).filter(Task.user_id == user_id).order_by(Task.due_at.asc()).all()
        else:
            return self.db.query(Task).filter(Task.user_id == user_id).order_by(Task.due_at.desc()).all()

    def sort_tasks_by_priority(self, user_id: str) -> List[Task]:
        """Sort tasks by priority (high, medium, low)."""
        priority_order = {"high": 1, "medium": 2, "low": 3}
        
        return self.db.query(Task).filter(Task.user_id == user_id)\
            .order_by(func.array_position(list(priority_order.keys()), Task.priority)).all()

    def sort_tasks_alphabetically(self, user_id: str, ascending: bool = True) -> List[Task]:
        """Sort tasks alphabetically by title."""
        if ascending:
            return self.db.query(Task).filter(Task.user_id == user_id).order_by(Task.title.asc()).all()
        else:
            return self.db.query(Task).filter(Task.user_id == user_id).order_by(Task.title.desc()).all()

    def search_tasks(self, user_id: str, search_term: str) -> List[Task]:
        """
        Search tasks by content, tags, or metadata.
        
        Args:
            user_id: ID of the user whose tasks to search
            search_term: Term to search for in title, description, or tags
            
        Returns:
            List of matching tasks
        """
        # Search in title and description
        title_desc_query = self.db.query(Task).filter(
            and_(
                Task.user_id == user_id,
                or_(
                    Task.title.ilike(f"%{search_term}%"),
                    Task.description.ilike(f"%{search_term}%")
                )
            )
        )
        
        # Search in tags (searching in the JSON string)
        tag_query = self.db.query(Task).filter(
            and_(
                Task.user_id == user_id,
                Task.tags.like(f'%{search_term}%')  # Simple text search in the JSON string
            )
        )
        
        # Combine results
        results = title_desc_query.union(tag_query).all()
        return results