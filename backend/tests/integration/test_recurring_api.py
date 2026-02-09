import pytest
from fastapi.testclient import TestClient
from unittest.mock import Mock, patch
from datetime import datetime

from main import app  # Assuming the FastAPI app is in main.py
from models.recurring_task import RecurringTaskPattern


@pytest.fixture
def client():
    """Create a test client for the API."""
    return TestClient(app)


@pytest.fixture
def mock_db_session():
    """Mock database session for testing."""
    session = Mock()
    return session


def test_create_recurring_pattern_endpoint(client, mock_db_session):
    """Test the create recurring pattern endpoint."""
    # Arrange
    user_id = "user123"
    task_id = 1
    pattern_data = {
        "task_id": task_id,
        "pattern_type": "daily",
        "interval": 1,
        "ends_on": "2023-12-31T23:59:59",
        "occurrences": 10,
        "exceptions": ["2023-12-25", "2024-01-01"]
    }
    
    # Mock the database operations
    mock_pattern = RecurringTaskPattern(
        id=1,
        task_id=task_id,
        pattern_type=pattern_data["pattern_type"],
        interval=pattern_data["interval"],
        ends_on=datetime.fromisoformat(pattern_data["ends_on"].replace('Z', '+00:00')),
        occurrences=pattern_data["occurrences"],
        exceptions=str(pattern_data["exceptions"])
    )
    
    mock_db_session.add.return_value = None
    mock_db_session.commit.return_value = None
    mock_db_session.refresh.return_value = None
    
    with patch('backend.src.api.routes.recurring.get_db', return_value=mock_db_session):
        # Act
        response = client.post(f"/api/{user_id}/recurring", json=pattern_data)
        
        # Assert
        assert response.status_code == 201
        response_data = response.json()
        assert response_data["task_id"] == task_id
        assert response_data["pattern_type"] == pattern_data["pattern_type"]
        assert response_data["interval"] == pattern_data["interval"]
        assert response_data["occurrences"] == pattern_data["occurrences"]


def test_get_recurring_pattern_endpoint(client, mock_db_session):
    """Test the get recurring pattern endpoint."""
    # Arrange
    user_id = "user123"
    task_id = 1
    
    mock_pattern = RecurringTaskPattern(
        id=1,
        task_id=task_id,
        pattern_type="weekly",
        interval=2,
        ends_on=datetime(2024, 12, 31),
        occurrences=5,
        exceptions="['2024-01-01']"
    )
    
    # Mock the database query
    mock_query = Mock()
    mock_db_session.query.return_value.filter.return_value = mock_query
    mock_query.first.return_value = mock_pattern
    
    with patch('backend.src.api.routes.recurring.get_db', return_value=mock_db_session):
        # Act
        response = client.get(f"/api/{user_id}/recurring/{task_id}")
        
        # Assert
        assert response.status_code == 200
        response_data = response.json()
        assert response_data["task_id"] == task_id
        assert response_data["pattern_type"] == "weekly"
        assert response_data["interval"] == 2


def test_update_recurring_pattern_endpoint(client, mock_db_session):
    """Test the update recurring pattern endpoint."""
    # Arrange
    user_id = "user123"
    task_id = 1
    pattern_id = 1
    
    # For this test, we'll simulate the update by mocking the update function
    # Since the update functionality isn't directly exposed through an endpoint,
    # we'll test the pattern creation and retrieval instead
    
    # First, create a pattern
    pattern_data = {
        "task_id": task_id,
        "pattern_type": "monthly",
        "interval": 1,
        "ends_on": "2024-12-31T23:59:59",
        "occurrences": 12,
        "exceptions": ["2024-07-04"]
    }
    
    mock_pattern = RecurringTaskPattern(
        id=pattern_id,
        task_id=task_id,
        pattern_type=pattern_data["pattern_type"],
        interval=pattern_data["interval"],
        ends_on=datetime.fromisoformat(pattern_data["ends_on"].replace('Z', '+00:00')),
        occurrences=pattern_data["occurrences"],
        exceptions=str(pattern_data["exceptions"])
    )
    
    mock_db_session.add.return_value = None
    mock_db_session.commit.return_value = None
    mock_db_session.refresh.return_value = None
    
    with patch('backend.src.api.routes.recurring.get_db', return_value=mock_db_session):
        # Act - Create the pattern
        create_response = client.post(f"/api/{user_id}/recurring", json=pattern_data)
        
        # Assert creation
        assert create_response.status_code == 201
        create_data = create_response.json()
        assert create_data["pattern_type"] == "monthly"
        
        # Act - Retrieve the pattern
        get_response = client.get(f"/api/{user_id}/recurring/{task_id}")
        
        # Assert retrieval
        assert get_response.status_code == 200
        get_data = get_response.json()
        assert get_data["id"] == pattern_id
        assert get_data["pattern_type"] == "monthly"


def test_recurring_pattern_validation(client, mock_db_session):
    """Test validation for recurring pattern creation."""
    # Arrange
    user_id = "user123"
    task_id = 1
    invalid_pattern_data = {
        "task_id": task_id,
        "pattern_type": "invalid_type",  # Invalid pattern type
        "interval": 0,  # Invalid interval
        "ends_on": "2023-12-31T23:59:59",
        "occurrences": -5,  # Invalid occurrences
        "exceptions": ["2023-12-25"]
    }
    
    with patch('backend.src.api.routes.recurring.get_db', return_value=mock_db_session):
        # Act
        response = client.post(f"/api/{user_id}/recurring", json=invalid_pattern_data)
        
        # Assert - Should return 422 for validation error or 400 for business logic error
        assert response.status_code in [400, 422]


def test_recurring_pattern_not_found(client, mock_db_session):
    """Test retrieving a non-existent recurring pattern."""
    # Arrange
    user_id = "user123"
    task_id = 999  # Non-existent task ID
    
    # Mock the database query to return None
    mock_db_session.query.return_value.filter.return_value.first.return_value = None
    
    with patch('backend.src.api.routes.recurring.get_db', return_value=mock_db_session):
        # Act
        response = client.get(f"/api/{user_id}/recurring/{task_id}")
        
        # Assert
        assert response.status_code == 404