"""
EventPublisher utility for the event-driven task management system.
Handles publishing events to Kafka via Dapr.
"""
import json
from datetime import datetime
from typing import Dict, Any
import asyncio
import logging

# Import Dapr client
from dapr.clients import DaprClient


class EventPublisher:
    """
    Utility class for publishing events to Kafka via Dapr pub/sub.
    """
    
    def __init__(self, dapr_client: DaprClient = None):
        self.dapr_client = dapr_client or DaprClient()
        self.logger = logging.getLogger(__name__)

    def publish_task_event(self, event_type: str, task_id: int, task_data: Dict[str, Any], user_id: str):
        """
        Publish a task event to the task-events topic.
        
        Args:
            event_type: Type of event (created, updated, completed, deleted)
            task_id: ID of the task
            task_data: Full task payload at the time of the event
            user_id: ID of the user who owns the task
        """
        # Validate inputs
        valid_event_types = ["created", "updated", "completed", "deleted"]
        if event_type not in valid_event_types:
            raise ValueError(f"Event type must be one of {valid_event_types}")
        
        if not user_id:
            raise ValueError("User ID is required")
        
        # Create the event payload
        event_payload = {
            "event_type": event_type,
            "task_id": task_id,
            "task_data": task_data,
            "user_id": user_id,
            "timestamp": datetime.utcnow().isoformat() + "Z"  # ISO 8601 format
        }
        
        # Publish to Dapr pub/sub
        try:
            with self.dapr_client as client:
                # Publish to the task-events topic
                client.publish_event(
                    pubsub_name='kafka-pubsub',  # This should match the Dapr component name
                    topic_name='task-events',
                    data=json.dumps(event_payload),
                    data_content_type='application/json'
                )
                self.logger.info(f"Published {event_type} event for task {task_id}")
        except Exception as e:
            self.logger.error(f"Failed to publish {event_type} event for task {task_id}: {str(e)}")
            raise

    def publish_reminder_event(self, task_id: int, title: str, due_at: datetime, remind_at: datetime, user_id: str):
        """
        Publish a reminder event to the reminders topic.
        
        Args:
            task_id: ID of the task
            title: Title of the task
            due_at: Due date of the task
            remind_at: Reminder time
            user_id: ID of the user who owns the task
        """
        # Validate inputs
        if not user_id:
            raise ValueError("User ID is required")
        
        if remind_at and remind_at <= datetime.utcnow():
            raise ValueError("Reminder time must be in the future")
        
        # Create the reminder event payload
        reminder_payload = {
            "task_id": task_id,
            "title": title,
            "due_at": due_at.isoformat() + "Z" if due_at else None,
            "remind_at": remind_at.isoformat() + "Z" if remind_at else None,
            "user_id": user_id,
            "timestamp": datetime.utcnow().isoformat() + "Z"  # ISO 8601 format
        }
        
        # Publish to Dapr pub/sub
        try:
            with self.dapr_client as client:
                # Publish to the reminders topic
                client.publish_event(
                    pubsub_name='kafka-pubsub',  # This should match the Dapr component name
                    topic_name='reminders',
                    data=json.dumps(reminder_payload),
                    data_content_type='application/json'
                )
                self.logger.info(f"Published reminder event for task {task_id}")
        except Exception as e:
            self.logger.error(f"Failed to publish reminder event for task {task_id}: {str(e)}")
            raise

    async def publish_task_event_async(self, event_type: str, task_id: int, task_data: Dict[str, Any], user_id: str):
        """
        Asynchronously publish a task event to the task-events topic.
        
        Args:
            event_type: Type of event (created, updated, completed, deleted)
            task_id: ID of the task
            task_data: Full task payload at the time of the event
            user_id: ID of the user who owns the task
        """
        # Validate inputs
        valid_event_types = ["created", "updated", "completed", "deleted"]
        if event_type not in valid_event_types:
            raise ValueError(f"Event type must be one of {valid_event_types}")
        
        if not user_id:
            raise ValueError("User ID is required")
        
        # Create the event payload
        event_payload = {
            "event_type": event_type,
            "task_id": task_id,
            "task_data": task_data,
            "user_id": user_id,
            "timestamp": datetime.utcnow().isoformat() + "Z"  # ISO 8601 format
        }
        
        # Publish to Dapr pub/sub asynchronously
        try:
            async with self.dapr_client as client:
                # Publish to the task-events topic
                await client.publish_event(
                    pubsub_name='kafka-pubsub',  # This should match the Dapr component name
                    topic_name='task-events',
                    data=json.dumps(event_payload),
                    data_content_type='application/json'
                )
                self.logger.info(f"Published {event_type} event for task {task_id}")
        except Exception as e:
            self.logger.error(f"Failed to publish {event_type} event for task {task_id}: {str(e)}")
            raise

    async def publish_reminder_event_async(self, task_id: int, title: str, due_at: datetime, remind_at: datetime, user_id: str):
        """
        Asynchronously publish a reminder event to the reminders topic.
        
        Args:
            task_id: ID of the task
            title: Title of the task
            due_at: Due date of the task
            remind_at: Reminder time
            user_id: ID of the user who owns the task
        """
        # Validate inputs
        if not user_id:
            raise ValueError("User ID is required")
        
        if remind_at and remind_at <= datetime.utcnow():
            raise ValueError("Reminder time must be in the future")
        
        # Create the reminder event payload
        reminder_payload = {
            "task_id": task_id,
            "title": title,
            "due_at": due_at.isoformat() + "Z" if due_at else None,
            "remind_at": remind_at.isoformat() + "Z" if remind_at else None,
            "user_id": user_id,
            "timestamp": datetime.utcnow().isoformat() + "Z"  # ISO 8601 format
        }
        
        # Publish to Dapr pub/sub asynchronously
        try:
            async with self.dapr_client as client:
                # Publish to the reminders topic
                await client.publish_event(
                    pubsub_name='kafka-pubsub',  # This should match the Dapr component name
                    topic_name='reminders',
                    data=json.dumps(reminder_payload),
                    data_content_type='application/json'
                )
                self.logger.info(f"Published reminder event for task {task_id}")
        except Exception as e:
            self.logger.error(f"Failed to publish reminder event for task {task_id}: {str(e)}")
            raise