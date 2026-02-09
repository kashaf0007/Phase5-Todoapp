"""
Event Publisher Module
Handles publishing task events to the event bus for the event-driven architecture.
"""

from typing import Dict, Any
import logging


class EventPublisher:
    """
    Publisher class for sending task-related events to the event bus.
    """

    def __init__(self, dapr_client):
        """
        Initialize EventPublisher with Dapr client.
        
        Args:
            dapr_client: Dapr client instance for publishing events
        """
        self.dapr_client = dapr_client
        self.logger = logging.getLogger(__name__)

    def publish_task_event(
        self,
        event_type: str,
        task_id: int,
        task_data: Dict[str, Any],
        user_id: str
    ) -> bool:
        """
        Publish a task event to the event bus.
        
        Args:
            event_type: Type of event (created, updated, completed, deleted)
            task_id: ID of the task involved in the event
            task_data: Dictionary containing task data
            user_id: ID of the user who owns the task
            
        Returns:
            True if event published successfully, False otherwise
        """
        try:
            # Prepare event data
            event_data = {
                "event_type": event_type,
                "task_id": task_id,
                "task_data": task_data,
                "user_id": user_id,
                "timestamp": task_data.get("updated_at") or task_data.get("created_at") or ""
            }
            
            # Publish event to Dapr pubsub
            # Using a generic topic name for task events
            topic_name = "task-events"
            
            self.dapr_client.publish_event(
                pubsub_name="taskpubsub",  # This should match your Dapr pubsub component name
                topic_name=topic_name,
                data=event_data,
                data_content_type="application/json"
            )
            
            self.logger.info(f"Published {event_type} event for task {task_id}")
            return True
            
        except Exception as e:
            self.logger.error(f"Failed to publish {event_type} event for task {task_id}: {str(e)}")
            return False