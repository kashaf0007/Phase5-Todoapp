"""
Task Service Module
Handles business logic for task operations with enhanced metadata capabilities.
"""

from typing import List, Optional
from sqlmodel import Session, select
from datetime import datetime
from ..models import Task


class TaskService:
    """
    Service class for handling task business logic with enhanced metadata capabilities.
    """

    def __init__(self, session: Session):
        """
        Initialize TaskService with database session.
        
        Args:
            session: Active database session
        """
        self.session = session

    def create_task_with_metadata(
        self,
        title: str,
        description: Optional[str],
        status: str,
        priority: str,
        tags: Optional[List[str]],
        due_at: Optional[datetime],
        remind_at: Optional[datetime],
        user_id: str,
        is_recurring: bool,
        recurrence_pattern: Optional[str]
    ) -> Task:
        """
        Create a new task with enhanced metadata.
        
        Args:
            title: Task title
            description: Optional task description
            status: Task status (pending, in_progress, completed)
            priority: Task priority (high, medium, low)
            tags: List of tags associated with the task
            due_at: Date and time when the task is due
            remind_at: Date and time when the user wants to be reminded
            user_id: ID of the user who owns the task
            is_recurring: Flag indicating if the task recurs
            recurrence_pattern: Pattern for recurrence (daily, weekly, monthly)
            
        Returns:
            Created Task object
            
        Raises:
            ValueError: If title is empty or invalid status/priority values
        """
        if not title or not title.strip():
            raise ValueError("Title cannot be empty")
        
        if status not in ["pending", "in_progress", "completed"]:
            raise ValueError(f"Invalid status: {status}. Must be one of: pending, in_progress, completed")
        
        if priority not in ["high", "medium", "low"]:
            raise ValueError(f"Invalid priority: {priority}. Must be one of: high, medium, low")
        
        # Convert tags list to JSON string if provided
        tags_json = None
        if tags:
            import json
            tags_json = json.dumps(tags)
        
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
            recurrence_pattern=recurrence_pattern,
            completed=False
        )
        
        self.session.add(task)
        self.session.commit()
        self.session.refresh(task)
        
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
        Update an existing task with enhanced metadata.
        
        Args:
            task_id: ID of the task to update
            title: Updated task title
            description: Updated task description
            status: Updated task status
            priority: Updated task priority
            tags: Updated list of tags associated with the task
            due_at: Updated date and time when the task is due
            remind_at: Updated date and time when the user wants to be reminded
            is_recurring: Updated flag indicating if the task recurs
            recurrence_pattern: Updated pattern for recurrence
            
        Returns:
            Updated Task object or None if task not found
        """
        task = self.session.get(Task, task_id)
        if not task:
            return None
        
        # Update fields if provided
        if title is not None:
            task.title = title
        if description is not None:
            task.description = description
        if status is not None:
            if status not in ["pending", "in_progress", "completed"]:
                raise ValueError(f"Invalid status: {status}. Must be one of: pending, in_progress, completed")
            task.status = status
        if priority is not None:
            if priority not in ["high", "medium", "low"]:
                raise ValueError(f"Invalid priority: {priority}. Must be one of: high, medium, low")
            task.priority = priority
        if tags is not None:
            import json
            task.tags = json.dumps(tags) if tags else None
        if due_at is not None:
            task.due_at = due_at
        if remind_at is not None:
            task.remind_at = remind_at
        if is_recurring is not None:
            task.is_recurring = is_recurring
        if recurrence_pattern is not None:
            task.recurrence_pattern = recurrence_pattern
        
        task.updated_at = datetime.utcnow()
        
        self.session.add(task)
        self.session.commit()
        self.session.refresh(task)
        
        return task

    def filter_tasks_by_status(self, user_id: str, status: str) -> List[Task]:
        """
        Filter tasks by status for a specific user.
        
        Args:
            user_id: ID of the user whose tasks to filter
            status: Status to filter by
            
        Returns:
            List of tasks matching the criteria
        """
        statement = select(Task).where(
            Task.user_id == user_id,
            Task.status == status
        ).order_by(Task.created_at.desc())
        
        return self.session.exec(statement).all()

    def filter_tasks_by_priority(self, user_id: str, priority: str) -> List[Task]:
        """
        Filter tasks by priority for a specific user.
        
        Args:
            user_id: ID of the user whose tasks to filter
            priority: Priority to filter by
            
        Returns:
            List of tasks matching the criteria
        """
        statement = select(Task).where(
            Task.user_id == user_id,
            Task.priority == priority
        ).order_by(Task.created_at.desc())
        
        return self.session.exec(statement).all()

    def filter_tasks_by_tags(self, user_id: str, tag: str) -> List[Task]:
        """
        Filter tasks by a specific tag for a specific user.
        
        Args:
            user_id: ID of the user whose tasks to filter
            tag: Tag to filter by
            
        Returns:
            List of tasks matching the criteria
        """
        # Since tags are stored as JSON, we need to search within the JSON
        # This is a simplified implementation - in a real app, you'd want to use
        # a proper JSON query for your database
        statement = select(Task).where(
            Task.user_id == user_id
        ).order_by(Task.created_at.desc())
        
        all_tasks = self.session.exec(statement).all()
        filtered_tasks = []
        
        for task in all_tasks:
            if task.tags:
                import json
                try:
                    tags_list = json.loads(task.tags)
                    if isinstance(tags_list, list) and tag in tags_list:
                        filtered_tasks.append(task)
                except json.JSONDecodeError:
                    # If tags isn't valid JSON, skip this task
                    continue
        
        return filtered_tasks

    def filter_tasks_by_due_date_range(
        self,
        user_id: str,
        due_after: Optional[datetime] = None,
        due_before: Optional[datetime] = None
    ) -> List[Task]:
        """
        Filter tasks by due date range for a specific user.
        
        Args:
            user_id: ID of the user whose tasks to filter
            due_after: Filter tasks with due date after this datetime
            due_before: Filter tasks with due date before this datetime
            
        Returns:
            List of tasks matching the criteria
        """
        statement = select(Task).where(Task.user_id == user_id)
        
        if due_after:
            statement = statement.where(Task.due_at >= due_after)
        if due_before:
            statement = statement.where(Task.due_at <= due_before)
        
        statement = statement.order_by(Task.created_at.desc())
        
        return self.session.exec(statement).all()

    def search_tasks(self, user_id: str, search_term: str) -> List[Task]:
        """
        Search tasks by content, tags, or metadata for a specific user.
        
        Args:
            user_id: ID of the user whose tasks to search
            search_term: Term to search for in task content or metadata
            
        Returns:
            List of tasks matching the search term
        """
        # Case-insensitive search in title and description
        statement = select(Task).where(
            Task.user_id == user_id
        ).order_by(Task.created_at.desc())
        
        all_tasks = self.session.exec(statement).all()
        results = []
        
        search_lower = search_term.lower()
        
        for task in all_tasks:
            # Check title and description
            if (
                search_lower in task.title.lower() or
                (task.description and search_lower in task.description.lower())
            ):
                results.append(task)
                continue
            
            # Check tags if they exist
            if task.tags:
                import json
                try:
                    tags_list = json.loads(task.tags)
                    if isinstance(tags_list, list):
                        for tag in tags_list:
                            if search_lower in tag.lower():
                                results.append(task)
                                break
                except json.JSONDecodeError:
                    # If tags isn't valid JSON, skip this task
                    continue
        
        return results