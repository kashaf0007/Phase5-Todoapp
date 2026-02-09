"""
TaskCompletedEventHandler for the event-driven task management system.
Handles task completion events and triggers recurring task creation.
"""
import json
from datetime import datetime
from typing import Dict, Any
from sqlmodel import Session, select

from models import Task
from models.task_event import TaskEvent
from models.recurring_task import RecurringTaskPattern
from services.recurring_service import RecurringTaskService
from services.event_publisher import EventPublisher
from dapr.clients import DaprClient


class TaskCompletedEventHandler:
    """
    Handler for task completion events that triggers recurring task creation.
    """
    
    def __init__(self, db_session: Session):
        self.db = db_session
        self.recurring_service = RecurringTaskService(db_session)

    def handle_task_completed_event(self, event_data: Dict[str, Any]):
        """
        Handle a task completed event.
        
        Args:
            event_data: Dictionary containing event information
        """
        # Extract task information from the event
        task_id = event_data.get('task_id')
        task_data = event_data.get('task_data', {})
        user_id = event_data.get('user_id')
        
        # Check if this task has a recurring pattern
        recurring_pattern = self.db.exec(
            select(RecurringTaskPattern).where(
                RecurringTaskPattern.task_id == task_id
            )
        ).first()
        
        if recurring_pattern:
            # Calculate the next occurrence based on the pattern
            last_occurrence = datetime.utcnow()  # Use current time as the last occurrence
            if task_data.get('completed_at'):
                last_occurrence = datetime.fromisoformat(task_data['completed_at'].replace('Z', '+00:00'))
            
            next_occurrence = self.recurring_service.calculate_next_occurrence(
                pattern_type=recurring_pattern.pattern_type,
                last_occurrence=last_occurrence,
                interval=recurring_pattern.interval,
                exceptions=json.loads(recurring_pattern.exceptions) if recurring_pattern.exceptions else None
            )
            
            # Check if the recurrence should continue
            should_continue = True
            
            # Check if we've exceeded the number of occurrences
            if recurring_pattern.occurrences is not None:
                # Count how many instances of this recurring task have been created
                # This would require tracking the original task ID somehow
                # For now, we'll assume continuation unless ends_on is in the past
                pass
            
            # Check if we've passed the end date
            if recurring_pattern.ends_on and next_occurrence > recurring_pattern.ends_on:
                should_continue = False
            
            if should_continue:
                # Create a new task instance based on the original task
                new_task = Task(
                    title=task_data.get('title'),
                    description=task_data.get('description'),
                    status='pending',  # New tasks start as pending
                    priority=task_data.get('priority', 'medium'),
                    tags=task_data.get('tags'),
                    due_at=task_data.get('due_at'),
                    remind_at=task_data.get('remind_at'),
                    user_id=user_id,
                    is_recurring=task_data.get('is_recurring', False),
                    recurrence_pattern=task_data.get('recurrence_pattern')
                )
                
                self.db.add(new_task)
                self.db.commit()
                self.db.refresh(new_task)
                
                # Publish task creation event
                new_task_data = {
                    "id": new_task.id,
                    "title": new_task.title,
                    "description": new_task.description,
                    "status": new_task.status,
                    "priority": new_task.priority,
                    "tags": new_task.tags,
                    "due_at": new_task.due_at.isoformat() if new_task.due_at else None,
                    "remind_at": new_task.remind_at.isoformat() if new_task.remind_at else None,
                    "user_id": new_task.user_id,
                    "is_recurring": new_task.is_recurring,
                    "recurrence_pattern": new_task.recurrence_pattern,
                    "completed": new_task.completed,
                    "created_at": new_task.created_at.isoformat(),
                    "updated_at": new_task.updated_at.isoformat() if new_task.updated_at else None,
                    "completed_at": new_task.completed_at.isoformat() if new_task.completed_at else None
                }
                
                with DaprClient() as dapr_client:
                    event_publisher = EventPublisher(dapr_client)
                    event_publisher.publish_task_event("created", new_task.id, new_task_data, new_task.user_id)
                
                print(f"Created new recurring task instance for task {task_id}, next instance ID: {new_task.id}")
            else:
                print(f"Recurring task {task_id} has reached its end condition, not creating new instance")
        else:
            print(f"Task {task_id} is not recurring, no new instance created")