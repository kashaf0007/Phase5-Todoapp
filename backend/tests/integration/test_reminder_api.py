import pytest
from fastapi.testclient import TestClient
from unittest.mock import Mock, patch
from datetime import datetime

from main import app  # Assuming the FastAPI app is in main.py
from models.reminder import Reminder


@pytest.fixture
def client():
    """Create a test client for the API."""
    return TestClient(app)


@pytest.fixture
def mock_db_session():
    """Mock database session for testing."""
    session = Mock()
    return session


def test_schedule_reminder_endpoint(client, mock_db_session):
    """Test the schedule reminder endpoint."""
    # Arrange
    user_id = "user123"
    task_id = 1
    reminder_data = {
        "task_id": task_id,
        "scheduled_time": "2023-12-31T09:00:00"
    }
    
    # Mock the database operations
    mock_reminder = Reminder(
        id=1,
        task_id=task_id,
        user_id=user_id,
        scheduled_time=datetime.fromisoformat(reminder_data["scheduled_time"]),
        sent=False
    )
    
    mock_db_session.add.return_value = None
    mock_db_session.commit.return_value = None
    mock_db_session.refresh.return_value = None
    
    with patch('backend.src.api.routes.reminders.get_db', return_value=mock_db_session):
        # Act
        response = client.post(f"/api/{user_id}/reminders", json=reminder_data)
        
        # Assert
        assert response.status_code == 201
        response_data = response.json()
        assert response_data["task_id"] == task_id
        assert response_data["user_id"] == user_id
        assert response_data["scheduled_time"] == reminder_data["scheduled_time"] + "+00:00"
        assert response_data["sent"] is False


def test_get_upcoming_reminders_endpoint(client, mock_db_session):
    """Test the get upcoming reminders endpoint."""
    # Arrange
    user_id = "user123"
    
    mock_reminders = [
        Reminder(
            id=1,
            task_id=1,
            user_id=user_id,
            scheduled_time=datetime(2023, 12, 31, 9, 0, 0),
            sent=False
        ),
        Reminder(
            id=2,
            task_id=2,
            user_id=user_id,
            scheduled_time=datetime(2024, 1, 1, 10, 0, 0),
            sent=False
        )
    ]
    
    # Mock the database query
    mock_query = Mock()
    mock_db_session.query.return_value.filter.return_value = mock_query
    mock_query.filter.return_value = mock_query
    mock_query.order_by.return_value = mock_query
    mock_query.all.return_value = mock_reminders
    
    with patch('backend.src.api.routes.reminders.get_db', return_value=mock_db_session):
        # Act
        response = client.get(f"/api/{user_id}/reminders")
        
        # Assert
        assert response.status_code == 200
        response_data = response.json()
        assert len(response_data) == 2
        for reminder in response_data:
            assert reminder["user_id"] == user_id
            assert reminder["sent"] is False


def test_cancel_reminder_endpoint(client, mock_db_session):
    """Test the cancel reminder endpoint."""
    # Arrange
    user_id = "user123"
    reminder_id = 1
    
    # Mock the existing reminder
    existing_reminder = Reminder(
        id=reminder_id,
        task_id=1,
        user_id=user_id,
        scheduled_time=datetime(2023, 12, 31, 9, 0, 0),
        sent=False
    )
    
    mock_db_session.query.return_value.filter.return_value.first.return_value = existing_reminder
    
    with patch('backend.src.api.routes.reminders.get_db', return_value=mock_db_session):
        # Act
        response = client.delete(f"/api/{user_id}/reminders/{reminder_id}")
        
        # Assert
        assert response.status_code == 204


def test_cancel_nonexistent_reminder_endpoint(client, mock_db_session):
    """Test canceling a non-existent reminder."""
    # Arrange
    user_id = "user123"
    reminder_id = 999  # Non-existent reminder ID
    
    # Mock the database query to return None
    mock_db_session.query.return_value.filter.return_value.first.return_value = None
    
    with patch('backend.src.api.routes.reminders.get_db', return_value=mock_db_session):
        # Act
        response = client.delete(f"/api/{user_id}/reminders/{reminder_id}")
        
        # Assert
        assert response.status_code == 404


def test_test_reminder_endpoint(client, mock_db_session):
    """Test the test reminder endpoint."""
    # Arrange
    user_id = "user123"
    task_id = 1
    reminder_data = {
        "task_id": task_id,
        "scheduled_time": "2023-12-31T09:00:00"
    }
    
    # Mock the database operations
    mock_reminder = Reminder(
        id=1,
        task_id=task_id,
        user_id=user_id,
        scheduled_time=datetime.fromisoformat(reminder_data["scheduled_time"]),
        sent=False
    )
    
    mock_db_session.add.return_value = None
    mock_db_session.commit.return_value = None
    mock_db_session.refresh.return_value = None
    
    with patch('backend.src.api.routes.reminders.get_db', return_value=mock_db_session):
        # Act
        response = client.post(f"/api/{user_id}/reminders/test", json=reminder_data)
        
        # Assert
        assert response.status_code == 200
        response_data = response.json()
        assert "message" in response_data
        assert "Test reminder scheduled" in response_data["message"]


def test_reminder_validation(client, mock_db_session):
    """Test validation for reminder scheduling."""
    # Arrange
    user_id = "user123"
    task_id = 1
    invalid_reminder_data = {
        "task_id": task_id,
        "scheduled_time": "2020-01-01T09:00:00"  # Past time
    }
    
    with patch('backend.src.api.routes.reminders.get_db', return_value=mock_db_session):
        # Act
        response = client.post(f"/api/{user_id}/reminders", json=invalid_reminder_data)
        
        # Assert - Should return 400 for validation error
        assert response.status_code == 400


def test_get_reminders_with_time_range(client, mock_db_session):
    """Test getting reminders with a specific time range."""
    # Arrange
    user_id = "user123"
    from_time = "2023-12-01T00:00:00"
    
    mock_reminders = [
        Reminder(
            id=1,
            task_id=1,
            user_id=user_id,
            scheduled_time=datetime(2023, 12, 15, 9, 0, 0),
            sent=False
        )
    ]
    
    # Mock the database query
    mock_query = Mock()
    mock_db_session.query.return_value.filter.return_value = mock_query
    mock_query.filter.return_value = mock_query
    mock_query.order_by.return_value = mock_query
    mock_query.all.return_value = mock_reminders
    
    with patch('backend.src.api.routes.reminders.get_db', return_value=mock_db_session):
        # Act
        response = client.get(f"/api/{user_id}/reminders?from_time={from_time}")
        
        # Assert
        assert response.status_code == 200
        response_data = response.json()
        assert len(response_data) == 1
        assert response_data[0]["user_id"] == user_id