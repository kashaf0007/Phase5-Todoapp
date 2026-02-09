"""
RecurringTaskService for the event-driven task management system.
Handles business logic for recurring tasks.
"""
from sqlalchemy.orm import Session
from sqlalchemy import and_
from typing import Optional
from datetime import datetime, timedelta
import json

from ..src.models.recurring_task import RecurringTaskPattern
from ..src.models.task import Task


class RecurringTaskService:
    """
    Service class for handling recurring task-related business logic.
    """
    
    def __init__(self, db_session: Session):
        self.db = db_session

    def create_pattern(
        self,
        task_id: int,
        pattern_type: str,
        interval: int = 1,
        ends_on: Optional[datetime] = None,
        occurrences: Optional[int] = None,
        exceptions: Optional[list] = None
    ) -> RecurringTaskPattern:
        """
        Create a recurring task pattern.
        
        Args:
            task_id: Reference to the original task
            pattern_type: Type of recurrence (daily, weekly, monthly)
            interval: Interval for recurrence (every N days/weeks/months)
            ends_on: Date when the recurrence should end
            occurrences: Number of occurrences before stopping
            exceptions: Specific dates when the recurrence should not happen
            
        Returns:
            Created RecurringTaskPattern object
        """
        # Validate inputs
        if pattern_type not in ["daily", "weekly", "monthly"]:
            raise ValueError("Pattern type must be one of 'daily', 'weekly', 'monthly'")
        
        if interval <= 0:
            raise ValueError("Interval must be greater than 0")
        
        if ends_on and occurrences:
            raise ValueError("Either 'ends_on' or 'occurrences' must be set, but not both")
        
        if exceptions and not isinstance(exceptions, list):
            raise ValueError("Exceptions must be a list of dates")
        
        # Create the recurring task pattern
        pattern = RecurringTaskPattern(
            task_id=task_id,
            pattern_type=pattern_type,
            interval=interval,
            ends_on=ends_on,
            occurrences=occurrences,
            exceptions=json.dumps(exceptions) if exceptions else None
        )
        
        self.db.add(pattern)
        self.db.commit()
        self.db.refresh(pattern)
        
        return pattern

    def update_pattern(
        self,
        pattern_id: int,
        pattern_type: Optional[str] = None,
        interval: Optional[int] = None,
        ends_on: Optional[datetime] = None,
        occurrences: Optional[int] = None,
        exceptions: Optional[list] = None
    ) -> Optional[RecurringTaskPattern]:
        """
        Update a recurring task pattern.
        
        Args:
            pattern_id: ID of the pattern to update
            pattern_type: Updated type of recurrence
            interval: Updated interval for recurrence
            ends_on: Updated date when the recurrence should end
            occurrences: Updated number of occurrences before stopping
            exceptions: Updated specific dates when the recurrence should not happen
            
        Returns:
            Updated RecurringTaskPattern object or None if not found
        """
        pattern = self.db.query(RecurringTaskPattern).filter(RecurringTaskPattern.id == pattern_id).first()
        if not pattern:
            return None
        
        # Validate and update inputs if provided
        if pattern_type is not None:
            if pattern_type not in ["daily", "weekly", "monthly"]:
                raise ValueError("Pattern type must be one of 'daily', 'weekly', 'monthly'")
            pattern.pattern_type = pattern_type
        
        if interval is not None:
            if interval <= 0:
                raise ValueError("Interval must be greater than 0")
            pattern.interval = interval
        
        if ends_on is not None and occurrences is not None:
            raise ValueError("Either 'ends_on' or 'occurrences' must be set, but not both")
        
        if ends_on is not None:
            pattern.ends_on = ends_on
            pattern.occurrences = None  # Reset occurrences if ends_on is set
        
        if occurrences is not None:
            pattern.occurrences = occurrences
            pattern.ends_on = None  # Reset ends_on if occurrences is set
        
        if exceptions is not None:
            if not isinstance(exceptions, list):
                raise ValueError("Exceptions must be a list of dates")
            pattern.exceptions = json.dumps(exceptions)
        
        self.db.commit()
        self.db.refresh(pattern)
        
        return pattern

    def calculate_next_occurrence(
        self,
        pattern_type: str,
        last_occurrence: datetime,
        interval: int = 1,
        exceptions: Optional[list] = None
    ) -> datetime:
        """
        Calculate the next occurrence based on the pattern.
        
        Args:
            pattern_type: Type of recurrence (daily, weekly, monthly)
            last_occurrence: Date of the last occurrence
            interval: Interval for recurrence (every N days/weeks/months)
            exceptions: Specific dates when the recurrence should not happen
            
        Returns:
            Datetime of the next occurrence
        """
        if pattern_type == "daily":
            next_date = last_occurrence + timedelta(days=interval)
        elif pattern_type == "weekly":
            next_date = last_occurrence + timedelta(weeks=interval)
        elif pattern_type == "monthly":
            # For monthly, we add months by adjusting the year and month
            month = last_occurrence.month - 1 + interval
            year = last_occurrence.year + month // 12
            month = month % 12 + 1
            day = min(last_occurrence.day, [31,
                                          29 if year % 4 == 0 and (year % 100 != 0 or year % 400 == 0) else 28,
                                          31, 30, 31, 30, 31, 31, 30, 31, 30, 31][month-1])
            next_date = last_occurrence.replace(year=year, month=month, day=day)
        else:
            raise ValueError("Invalid pattern type. Must be 'daily', 'weekly', or 'monthly'")
        
        # Handle exceptions - if the calculated date is in the exceptions list,
        # we need to find the next valid date
        if exceptions:
            while next_date.strftime('%Y-%m-%d') in exceptions:
                if pattern_type == "daily":
                    next_date += timedelta(days=1)
                elif pattern_type == "weekly":
                    next_date += timedelta(weeks=1)
                elif pattern_type == "monthly":
                    # Adjust for monthly pattern
                    month = next_date.month
                    year = next_date.year
                    if month == 12:
                        month = 1
                        year += 1
                    else:
                        month += 1
                    day = min(next_date.day, [31,
                                              29 if year % 4 == 0 and (year % 100 != 0 or year % 400 == 0) else 28,
                                              31, 30, 31, 30, 31, 31, 30, 31, 30, 31][month-1])
                    next_date = next_date.replace(year=year, month=month, day=day)
        
        return next_date

    def create_next_instance_from_recurring_task(self, original_task: Task) -> Task:
        """
        Create the next instance of a recurring task based on the original task's pattern.
        
        Args:
            original_task: The original recurring task
            
        Returns:
            New task instance based on the recurring pattern
        """
        # Calculate the next occurrence date based on the pattern
        last_occurrence = original_task.completed_at or datetime.utcnow()
        next_occurrence = self.calculate_next_occurrence(
            pattern_type=original_task.recurrence_pattern,
            last_occurrence=last_occurrence,
            interval=1,  # Using interval of 1 for now, could be extended to support custom intervals
            exceptions=json.loads(original_task.exceptions) if original_task.exceptions else None
        )
        
        # Create a new task with the same properties as the original
        new_task = Task(
            title=original_task.title,
            description=original_task.description,
            status="pending",  # New tasks start as pending
            priority=original_task.priority,
            tags=original_task.tags,
            due_at=original_task.due_at,
            remind_at=original_task.remind_at,
            user_id=original_task.user_id,
            is_recurring=original_task.is_recurring,
            recurrence_pattern=original_task.recurrence_pattern
        )
        
        self.db.add(new_task)
        self.db.commit()
        self.db.refresh(new_task)
        
        return new_task