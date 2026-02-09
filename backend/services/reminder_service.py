"""
ReminderService for the event-driven task management system.
Handles business logic for time-based reminders.
"""
from sqlalchemy.orm import Session
from sqlalchemy import and_, or_
from typing import List, Optional
from datetime import datetime

from ..src.models.reminder import Reminder
from ..src.models.task import Task


class ReminderService:
    """
    Service class for handling reminder-related business logic.
    """

    def __init__(self, db_session: Session):
        self.db = db_session

    def schedule_reminder(
        self,
        task_id: int,
        user_id: str,
        scheduled_time: datetime
    ) -> Reminder:
        """
        Schedule a reminder for a task.
        
        Args:
            task_id: Reference to the task
            user_id: Identifier of the user who owns the task
            scheduled_time: Time when the reminder should be sent
            
        Returns:
            Created Reminder object
        """
        # Validate inputs
        if scheduled_time <= datetime.utcnow():
            raise ValueError("Scheduled time must be in the future")
        
        if not user_id:
            raise ValueError("User ID is required")
        
        # Create the reminder
        reminder = Reminder(
            task_id=task_id,
            user_id=user_id,
            scheduled_time=scheduled_time
        )
        
        self.db.add(reminder)
        self.db.commit()
        self.db.refresh(reminder)
        
        return reminder

    def cancel_reminder(self, reminder_id: int) -> bool:
        """
        Cancel a scheduled reminder.
        
        Args:
            reminder_id: ID of the reminder to cancel
            
        Returns:
            True if the reminder was cancelled, False if not found
        """
        reminder = self.db.query(Reminder).filter(Reminder.id == reminder_id).first()
        if not reminder:
            return False
        
        # We could either delete the reminder or mark it as cancelled
        # For now, let's delete it
        self.db.delete(reminder)
        self.db.commit()
        
        return True

    def get_upcoming_reminders(self, user_id: str, from_time: Optional[datetime] = None) -> List[Reminder]:
        """
        Get upcoming reminders for a user.
        
        Args:
            user_id: Identifier of the user
            from_time: Optional start time to filter reminders from
            
        Returns:
            List of upcoming reminders
        """
        query = self.db.query(Reminder).filter(
            and_(
                Reminder.user_id == user_id,
                Reminder.sent == False,
                Reminder.scheduled_time > datetime.utcnow()
            )
        )
        
        if from_time:
            query = query.filter(Reminder.scheduled_time >= from_time)
        
        return query.order_by(Reminder.scheduled_time.asc()).all()

    def get_reminders_for_task(self, task_id: int) -> List[Reminder]:
        """
        Get all reminders for a specific task.
        
        Args:
            task_id: ID of the task
            
        Returns:
            List of reminders for the task
        """
        return self.db.query(Reminder).filter(Reminder.task_id == task_id).all()

    def mark_reminder_as_sent(self, reminder_id: int) -> Optional[Reminder]:
        """
        Mark a reminder as sent.
        
        Args:
            reminder_id: ID of the reminder to mark as sent
            
        Returns:
            Updated Reminder object or None if not found
        """
        reminder = self.db.query(Reminder).filter(Reminder.id == reminder_id).first()
        if not reminder:
            return None
        
        reminder.sent = True
        reminder.sent_at = datetime.utcnow()
        
        self.db.commit()
        self.db.refresh(reminder)
        
        return reminder

    def get_reminders_by_time_range(self, user_id: str, start_time: datetime, end_time: datetime) -> List[Reminder]:
        """
        Get reminders for a user within a specific time range.
        
        Args:
            user_id: Identifier of the user
            start_time: Start of the time range
            end_time: End of the time range
            
        Returns:
            List of reminders within the specified time range
        """
        return self.db.query(Reminder).filter(
            and_(
                Reminder.user_id == user_id,
                Reminder.scheduled_time >= start_time,
                Reminder.scheduled_time <= end_time
            )
        ).order_by(Reminder.scheduled_time.asc()).all()