import pytest
from unittest.mock import Mock, MagicMock
from datetime import datetime, timedelta

from models.reminder import Reminder
from services.reminder_service import ReminderService


@pytest.fixture
def mock_db_session():
    """Mock database session for testing."""
    session = Mock()
    return session


@pytest.fixture
def reminder_service(mock_db_session):
    """Create a ReminderService instance with mocked dependencies."""
    return ReminderService(mock_db_session)


def test_schedule_reminder_success(reminder_service, mock_db_session):
    """Test successful scheduling of a reminder."""
    # Arrange
    task_id = 1
    user_id = "user123"
    scheduled_time = datetime(2023, 12, 31, 9, 0, 0)
    
    # Mock the database operations
    mock_reminder = Reminder(
        id=1,
        task_id=task_id,
        user_id=user_id,
        scheduled_time=scheduled_time
    )
    
    mock_db_session.add.return_value = None
    mock_db_session.commit.return_value = None
    mock_db_session.refresh.return_value = None
    
    # Act
    result = reminder_service.schedule_reminder(
        task_id=task_id,
        user_id=user_id,
        scheduled_time=scheduled_time
    )
    
    # Assert
    assert result.task_id == task_id
    assert result.user_id == user_id
    assert result.scheduled_time == scheduled_time
    assert result.sent is False
    mock_db_session.add.assert_called_once()
    mock_db_session.commit.assert_called_once()


def test_cancel_reminder_success(reminder_service, mock_db_session):
    """Test successful cancellation of a reminder."""
    # Arrange
    reminder_id = 1
    existing_reminder = Reminder(
        id=reminder_id,
        task_id=1,
        user_id="user123",
        scheduled_time=datetime(2023, 12, 31, 9, 0, 0)
    )
    
    mock_db_session.query.return_value.filter.return_value.first.return_value = existing_reminder
    
    # Act
    result = reminder_service.cancel_reminder(reminder_id)
    
    # Assert
    assert result is True
    mock_db_session.delete.assert_called_once_with(existing_reminder)
    mock_db_session.commit.assert_called_once()


def test_cancel_reminder_not_found(reminder_service, mock_db_session):
    """Test cancellation of a non-existent reminder."""
    # Arrange
    reminder_id = 999  # Non-existent reminder ID
    mock_db_session.query.return_value.filter.return_value.first.return_value = None
    
    # Act
    result = reminder_service.cancel_reminder(reminder_id)
    
    # Assert
    assert result is False


def test_get_upcoming_reminders(reminder_service, mock_db_session):
    """Test retrieving upcoming reminders for a user."""
    # Arrange
    user_id = "user123"
    future_time = datetime.now() + timedelta(hours=1)
    
    mock_query = Mock()
    mock_db_session.query.return_value.filter.return_value = mock_query
    mock_query.order_by.return_value = mock_query
    mock_query.all.return_value = [
        Reminder(
            id=1,
            task_id=1,
            user_id=user_id,
            scheduled_time=future_time,
            sent=False
        )
    ]
    
    # Act
    result = reminder_service.get_upcoming_reminders(user_id)
    
    # Assert
    assert len(result) == 1
    assert result[0].user_id == user_id
    assert result[0].scheduled_time == future_time
    assert result[0].sent is False


def test_get_upcoming_reminders_with_time_range(reminder_service, mock_db_session):
    """Test retrieving upcoming reminders within a specific time range."""
    # Arrange
    user_id = "user123"
    from_time = datetime.now() + timedelta(minutes=30)
    future_time = datetime.now() + timedelta(hours=1)
    
    mock_query = Mock()
    mock_db_session.query.return_value.filter.return_value = mock_query
    mock_query.filter.return_value = mock_query
    mock_query.order_by.return_value = mock_query
    mock_query.all.return_value = [
        Reminder(
            id=1,
            task_id=1,
            user_id=user_id,
            scheduled_time=future_time,
            sent=False
        )
    ]
    
    # Act
    result = reminder_service.get_upcoming_reminders(user_id, from_time=from_time)
    
    # Assert
    assert len(result) == 1
    assert result[0].user_id == user_id
    assert result[0].scheduled_time == future_time


def test_mark_reminder_as_sent_success(reminder_service, mock_db_session):
    """Test successfully marking a reminder as sent."""
    # Arrange
    reminder_id = 1
    existing_reminder = Reminder(
        id=reminder_id,
        task_id=1,
        user_id="user123",
        scheduled_time=datetime(2023, 12, 31, 9, 0, 0),
        sent=False
    )
    
    mock_db_session.query.return_value.filter.return_value.first.return_value = existing_reminder
    
    # Act
    result = reminder_service.mark_reminder_as_sent(reminder_id)
    
    # Assert
    assert result is not None
    assert result.sent is True
    assert result.sent_at is not None
    mock_db_session.commit.assert_called_once()


def test_mark_reminder_as_sent_not_found(reminder_service, mock_db_session):
    """Test marking a non-existent reminder as sent."""
    # Arrange
    reminder_id = 999  # Non-existent reminder ID
    mock_db_session.query.return_value.filter.return_value.first.return_value = None
    
    # Act
    result = reminder_service.mark_reminder_as_sent(reminder_id)
    
    # Assert
    assert result is None


def test_get_reminders_for_task(reminder_service, mock_db_session):
    """Test retrieving all reminders for a specific task."""
    # Arrange
    task_id = 1
    mock_query = Mock()
    mock_db_session.query.return_value.filter.return_value = mock_query
    mock_query.all.return_value = [
        Reminder(
            id=1,
            task_id=task_id,
            user_id="user123",
            scheduled_time=datetime(2023, 12, 31, 9, 0, 0)
        ),
        Reminder(
            id=2,
            task_id=task_id,
            user_id="user123",
            scheduled_time=datetime(2024, 1, 1, 9, 0, 0)
        )
    ]
    
    # Act
    result = reminder_service.get_reminders_for_task(task_id)
    
    # Assert
    assert len(result) == 2
    assert all(reminder.task_id == task_id for reminder in result)


def test_get_reminders_by_time_range(reminder_service, mock_db_session):
    """Test retrieving reminders within a specific time range."""
    # Arrange
    user_id = "user123"
    start_time = datetime(2023, 12, 1)
    end_time = datetime(2023, 12, 31)
    
    mock_query = Mock()
    mock_db_session.query.return_value.filter.return_value = mock_query
    mock_query.filter.return_value = mock_query
    mock_query.order_by.return_value = mock_query
    mock_query.all.return_value = [
        Reminder(
            id=1,
            task_id=1,
            user_id=user_id,
            scheduled_time=datetime(2023, 12, 15, 9, 0, 0)
        )
    ]
    
    # Act
    result = reminder_service.get_reminders_by_time_range(user_id, start_time, end_time)
    
    # Assert
    assert len(result) == 1
    assert result[0].user_id == user_id
    assert start_time <= result[0].scheduled_time <= end_time