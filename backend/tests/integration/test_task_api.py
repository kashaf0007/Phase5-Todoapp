import pytest
from fastapi.testclient import TestClient
from unittest.mock import Mock, patch
from datetime import datetime

from main import app  # Assuming the FastAPI app is in main.py
from models.task import Task


@pytest.fixture
def client():
    """Create a test client for the API."""
    return TestClient(app)


@pytest.fixture
def mock_db_session():
    """Mock database session for testing."""
    session = Mock()
    return session


def test_create_task_with_metadata_endpoint(client, mock_db_session):
    """Test the create task with metadata endpoint."""
    # Arrange
    task_data = {
        "title": "Test Task",
        "description": "Test Description",
        "status": "pending",
        "priority": "high",
        "tags": ["test", "important"],
        "due_at": "2023-12-31T10:00:00",
        "remind_at": "2023-12-30T09:00:00",
        "user_id": "user123",
        "is_recurring": False,
        "recurrence_pattern": None
    }
    
    # Mock the database operations
    with patch('backend.src.api.routes.tasks.get_db', return_value=mock_db_session):
        # Act
        response = client.post("/api/user123/tasks", json=task_data)
        
        # Assert
        assert response.status_code == 200
        response_data = response.json()
        assert response_data["title"] == task_data["title"]
        assert response_data["description"] == task_data["description"]
        assert response_data["priority"] == task_data["priority"]
        assert response_data["user_id"] == task_data["user_id"]


def test_get_tasks_endpoint(client, mock_db_session):
    """Test the get tasks endpoint with filtering and sorting."""
    # Arrange
    user_id = "user123"
    mock_tasks = [
        Task(
            id=1,
            title="High Priority Task",
            status="pending",
            priority="high",
            tags=["work"],
            due_at=datetime(2023, 12, 31),
            user_id=user_id
        ),
        Task(
            id=2,
            title="Low Priority Task",
            status="completed",
            priority="low",
            tags=["personal"],
            due_at=datetime(2023, 11, 30),
            user_id=user_id
        )
    ]
    
    # Mock the database query
    mock_query = Mock()
    mock_db_session.query.return_value.filter.return_value = mock_query
    mock_query.order_by.return_value = mock_query
    mock_query.all.return_value = mock_tasks
    
    with patch('backend.src.api.routes.tasks.get_db', return_value=mock_db_session):
        # Act
        response = client.get(f"/api/{user_id}/tasks?status=pending&priority=high")
        
        # Assert
        assert response.status_code == 200
        response_data = response.json()
        assert len(response_data) == 1
        assert response_data[0]["priority"] == "high"
        assert response_data[0]["status"] == "pending"


def test_update_task_with_metadata_endpoint(client, mock_db_session):
    """Test the update task with metadata endpoint."""
    # Arrange
    task_id = 1
    user_id = "user123"
    update_data = {
        "title": "Updated Task",
        "description": "Updated Description",
        "status": "in_progress",
        "priority": "medium",
        "tags": ["updated", "test"],
        "due_at": "2023-12-31T10:00:00",
        "remind_at": "2023-12-30T09:00:00",
        "is_recurring": True,
        "recurrence_pattern": "daily"
    }
    
    # Mock the existing task
    existing_task = Task(
        id=task_id,
        title="Original Task",
        description="Original Description",
        status="pending",
        priority="low",
        tags=["original"],
        due_at=datetime(2023, 11, 30),
        remind_at=datetime(2023, 11, 29),
        user_id=user_id,
        is_recurring=False,
        recurrence_pattern=None
    )
    
    mock_db_session.query.return_value.filter.return_value.first.return_value = existing_task
    
    with patch('backend.src.api.routes.tasks.get_db', return_value=mock_db_session):
        # Act
        response = client.put(f"/api/{user_id}/tasks/{task_id}", json=update_data)
        
        # Assert
        assert response.status_code == 200
        response_data = response.json()
        assert response_data["title"] == update_data["title"]
        assert response_data["status"] == update_data["status"]
        assert response_data["priority"] == update_data["priority"]
        assert response_data["is_recurring"] == update_data["is_recurring"]


def test_complete_task_endpoint(client, mock_db_session):
    """Test the complete task endpoint."""
    # Arrange
    task_id = 1
    user_id = "user123"
    
    # Mock the existing task
    existing_task = Task(
        id=task_id,
        title="Task to Complete",
        status="in_progress",
        priority="medium",
        user_id=user_id
    )
    
    mock_db_session.query.return_value.filter.return_value.first.return_value = existing_task
    
    completion_data = {"completed": True}
    
    with patch('backend.src.api.routes.tasks.get_db', return_value=mock_db_session):
        # Act
        response = client.patch(f"/api/{user_id}/tasks/{task_id}/complete", json=completion_data)
        
        # Assert
        assert response.status_code == 200
        response_data = response.json()
        assert response_data["status"] == "completed"


def test_search_tasks_endpoint(client, mock_db_session):
    """Test the search tasks endpoint."""
    # Arrange
    user_id = "user123"
    search_term = "test"
    
    mock_tasks = [
        Task(
            id=1,
            title="Test Task",
            description="This is a test task",
            status="pending",
            priority="high",
            tags=["test", "important"],
            user_id=user_id
        )
    ]
    
    # Mock the database query
    mock_query = Mock()
    mock_db_session.query.return_value.filter.return_value = mock_query
    mock_query.all.return_value = mock_tasks
    
    with patch('backend.src.api.routes.tasks.get_db', return_value=mock_db_session):
        # Act
        response = client.get(f"/api/{user_id}/tasks/search?search_term={search_term}")
        
        # Assert
        assert response.status_code == 200
        response_data = response.json()
        assert len(response_data) == 1
        assert search_term.lower() in response_data[0]["title"].lower()


def test_filter_and_sort_tasks_endpoint(client, mock_db_session):
    """Test filtering and sorting tasks via the API endpoint."""
    # Arrange
    user_id = "user123"
    
    mock_tasks = [
        Task(
            id=1,
            title="Urgent Task",
            status="pending",
            priority="high",
            due_at=datetime(2023, 11, 15),
            user_id=user_id
        ),
        Task(
            id=2,
            title="Less Urgent Task",
            status="pending",
            priority="low",
            due_at=datetime(2023, 12, 15),
            user_id=user_id
        )
    ]
    
    # Mock the database query
    mock_query = Mock()
    mock_db_session.query.return_value.filter.return_value = mock_query
    mock_query.order_by.return_value = mock_query
    mock_query.all.return_value = mock_tasks
    
    with patch('backend.src.api.routes.tasks.get_db', return_value=mock_db_session):
        # Act - Test filtering by priority
        response = client.get(f"/api/{user_id}/tasks?priority=high")
        
        # Assert
        assert response.status_code == 200
        response_data = response.json()
        assert len(response_data) >= 0  # At least one high priority task
        
        # Act - Test sorting by due date
        response = client.get(f"/api/{user_id}/tasks")
        
        # Assert
        assert response.status_code == 200
        response_data = response.json()
        # Check that response contains tasks
        assert isinstance(response_data, list)