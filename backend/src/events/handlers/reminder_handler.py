"""
ReminderEventHandler for the event-driven task management system.
Handles reminder events and triggers notifications.
"""
import asyncio
from datetime import datetime
from typing import Dict, Any
from sqlmodel import Session, select

from models import Task
from models.reminder import Reminder
from services.reminder_service import ReminderService
from services.event_publisher import EventPublisher
from dapr.clients import DaprClient


class ReminderEventHandler:
    """
    Handler for reminder events that triggers notifications.
    """
    
    def __init__(self, db_session: Session):
        self.db = db_session
        self.reminder_service = ReminderService(db_session)

    def handle_reminder_event(self, event_data: Dict[str, Any]):
        """
        Handle a reminder event.
        
        Args:
            event_data: Dictionary containing reminder event information
        """
        task_id = event_data.get('task_id')
        user_id = event_data.get('user_id')
        scheduled_time = event_data.get('scheduled_time')
        
        # Find the reminder in the database
        reminder = self.db.exec(
            select(Reminder).where(
                Reminder.task_id == task_id,
                Reminder.user_id == user_id,
                Reminder.scheduled_time == scheduled_time
            )
        ).first()
        
        if reminder:
            # Mark the reminder as sent
            updated_reminder = self.reminder_service.mark_reminder_as_sent(reminder.id)
            
            if updated_reminder:
                print(f"Reminder for task {task_id} sent to user {user_id}")
                
                # Optionally, publish an event to notify other services
                # that the reminder has been sent
                with DaprClient() as dapr_client:
                    event_publisher = EventPublisher(dapr_client)
                    # We could publish a "reminder_sent" event here if needed
            else:
                print(f"Failed to mark reminder {reminder.id} as sent")
        else:
            print(f"No reminder found for task {task_id} and user {user_id}")

    async def schedule_reminder_via_dapr_jobs(self, task_id: int, user_id: str, scheduled_time: datetime):
        """
        Schedule a reminder using Dapr Jobs API.
        
        Args:
            task_id: ID of the task to remind about
            user_id: ID of the user to remind
            scheduled_time: When the reminder should be triggered
        """
        # This is a conceptual implementation - the actual Dapr Jobs API
        # integration would depend on the specific Dapr SDK implementation
        print(f"Scheduling reminder for task {task_id} at {scheduled_time} via Dapr Jobs API")
        
        # In a real implementation, this would use the Dapr Jobs API to schedule
        # the execution of the reminder at the specified time
        # For now, we'll just log the intent