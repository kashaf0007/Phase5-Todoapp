import pytest
from unittest.mock import Mock, patch
from datetime import datetime

from models.task import Task
from models.recurring_task import RecurringTaskPattern
from events.handlers.task_completed_handler import TaskCompletedEventHandler


@pytest.fixture
def mock_db_session():
    """Mock database session for testing."""
    session = Mock()
    return session


@pytest.fixture
def task_completed_handler(mock_db_session):
    """Create a TaskCompletedEventHandler instance with mocked dependencies."""
    return TaskCompletedEventHandler(mock_db_session)


def test_handle_task_completed_event_non_recurring(task_completed_handler, mock_db_session):
    """Test handling a task completed event for a non-recurring task."""
    # Arrange
    event_data = {
        "task_id": 1,
        "task_data": {
            "id": 1,
            "title": "Non-Recurring Task",
            "description": "A task that doesn't repeat",
            "status": "completed",
            "priority": "medium",
            "tags": ["test"],
            "due_at": "2023-12-31T23:59:59",
            "remind_at": "2023-12-31T22:59:59",
            "user_id": "user123",
            "is_recurring": False,
            "recurrence_pattern": None,
            "completed_at": "2023-12-30T10:00:00"
        },
        "user_id": "user123",
        "timestamp": "2023-12-30T10:00:00Z"
    }
    
    # Mock the database query to return None (no recurring pattern)
    mock_db_session.exec.return_value.first.return_value = None
    
    # Act
    task_completed_handler.handle_task_completed_event(event_data)
    
    # Assert
    # Verify that no new task was created since the task wasn't recurring
    mock_db_session.add.assert_not_called()


def test_handle_task_completed_event_recurring(task_completed_handler, mock_db_session):
    """Test handling a task completed event for a recurring task."""
    # Arrange
    event_data = {
        "task_id": 1,
        "task_data": {
            "id": 1,
            "title": "Recurring Task",
            "description": "A task that repeats",
            "status": "completed",
            "priority": "high",
            "tags": ["recurring", "important"],
            "due_at": "2023-12-31T23:59:59",
            "remind_at": "2023-12-31T22:59:59",
            "user_id": "user123",
            "is_recurring": True,
            "recurrence_pattern": "daily",
            "completed_at": "2023-12-30T10:00:00"
        },
        "user_id": "user123",
        "timestamp": "2023-12-30T10:00:00Z"
    }
    
    # Mock the recurring task pattern
    recurring_pattern = RecurringTaskPattern(
        id=1,
        task_id=1,
        pattern_type="daily",
        interval=1,
        ends_on=None,
        occurrences=None,
        exceptions=None
    )
    
    # Mock the database query to return the recurring pattern
    mock_db_session.exec.return_value.first.return_value = recurring_pattern
    
    # Mock the recurring service
    with patch('events.handlers.task_completed_handler.RecurringTaskService') as mock_recurring_service_class:
        mock_recurring_service = Mock()
        mock_recurring_service.calculate_next_occurrence.return_value = datetime(2023, 12, 31, 10, 0, 0)
        mock_recurring_service_class.return_value = mock_recurring_service
        
        # Mock the new task creation
        new_task = Task(
            id=2,
            title=event_data["task_data"]["title"],
            description=event_data["task_data"]["description"],
            status="pending",
            priority=event_data["task_data"]["priority"],
            tags=event_data["task_data"]["tags"],
            due_at=datetime.fromisoformat(event_data["task_data"]["due_at"]),
            remind_at=datetime.fromisoformat(event_data["task_data"]["remind_at"]),
            user_id=event_data["user_id"],
            is_recurring=event_data["task_data"]["is_recurring"],
            recurrence_pattern=event_data["task_data"]["recurrence_pattern"]
        )
        
        # Act
        task_completed_handler.handle_task_completed_event(event_data)
        
        # Assert
        # Verify that a new task was created
        mock_db_session.add.assert_called_once()
        mock_db_session.commit.assert_called_once()


def test_handle_task_completed_event_recurring_with_end_condition(task_completed_handler, mock_db_session):
    """Test handling a task completed event for a recurring task that has reached its end condition."""
    # Arrange
    event_data = {
        "task_id": 1,
        "task_data": {
            "id": 1,
            "title": "Recurring Task",
            "description": "A task that repeats",
            "status": "completed",
            "priority": "high",
            "tags": ["recurring", "important"],
            "due_at": "2023-12-31T23:59:59",
            "remind_at": "2023-12-31T22:59:59",
            "user_id": "user123",
            "is_recurring": True,
            "recurrence_pattern": "daily",
            "completed_at": "2023-12-31T10:00:00"
        },
        "user_id": "user123",
        "timestamp": "2023-12-31T10:00:00Z"
    }
    
    # Mock the recurring task pattern with an end date in the past
    recurring_pattern = RecurringTaskPattern(
        id=1,
        task_id=1,
        pattern_type="daily",
        interval=1,
        ends_on=datetime(2023, 12, 30),  # End date is before the task completion
        occurrences=None,
        exceptions=None
    )
    
    # Mock the database query to return the recurring pattern
    mock_db_session.exec.return_value.first.return_value = recurring_pattern
    
    # Mock the recurring service
    with patch('events.handlers.task_completed_handler.RecurringTaskService') as mock_recurring_service_class:
        mock_recurring_service = Mock()
        mock_recurring_service.calculate_next_occurrence.return_value = datetime(2023, 12, 31, 10, 0, 0)
        mock_recurring_service_class.return_value = mock_recurring_service
        
        # Act
        task_completed_handler.handle_task_completed_event(event_data)
        
        # Assert
        # Verify that no new task was created because the recurrence has ended
        mock_db_session.add.assert_not_called()


def test_handle_task_completed_event_with_occurrences_limit(task_completed_handler, mock_db_session):
    """Test handling a task completed event for a recurring task with occurrence limits."""
    # Arrange
    event_data = {
        "task_id": 1,
        "task_data": {
            "id": 1,
            "title": "Recurring Task",
            "description": "A task that repeats",
            "status": "completed",
            "priority": "high",
            "tags": ["recurring", "important"],
            "due_at": "2023-12-31T23:59:59",
            "remind_at": "2023-12-31T22:59:59",
            "user_id": "user123",
            "is_recurring": True,
            "recurrence_pattern": "daily",
            "completed_at": "2023-12-30T10:00:00"
        },
        "user_id": "user123",
        "timestamp": "2023-12-30T10:00:00Z"
    }
    
    # Mock the recurring task pattern with occurrence limit
    recurring_pattern = RecurringTaskPattern(
        id=1,
        task_id=1,
        pattern_type="daily",
        interval=1,
        ends_on=None,
        occurrences=1,  # Only 1 occurrence allowed
        exceptions=None
    )
    
    # Mock the database query to return the recurring pattern
    mock_db_session.exec.return_value.first.return_value = recurring_pattern
    
    # Mock the recurring service
    with patch('events.handlers.task_completed_handler.RecurringTaskService') as mock_recurring_service_class:
        mock_recurring_service = Mock()
        mock_recurring_service.calculate_next_occurrence.return_value = datetime(2023, 12, 31, 10, 0, 0)
        mock_recurring_service_class.return_value = mock_recurring_service
        
        # Act
        task_completed_handler.handle_task_completed_event(event_data)
        
        # Assert
        # Verify that no new task was created because the occurrence limit was reached
        mock_db_session.add.assert_not_called()