import pytest
from unittest.mock import Mock, MagicMock
from datetime import datetime

from models.task import Task
from services.task_service import TaskService


@pytest.fixture
def mock_db_session():
    """Mock database session for testing."""
    session = Mock()
    return session


@pytest.fixture
def task_service(mock_db_session):
    """Create a TaskService instance with mocked dependencies."""
    return TaskService(mock_db_session)


def test_create_task_with_metadata_success(task_service, mock_db_session):
    """Test successful creation of a task with metadata."""
    # Arrange
    task_data = {
        "title": "Test Task",
        "description": "Test Description",
        "status": "pending",
        "priority": "high",
        "tags": ["test", "important"],
        "due_at": datetime(2023, 12, 31),
        "remind_at": datetime(2023, 12, 30),
        "user_id": "user123",
        "is_recurring": False,
        "recurrence_pattern": None
    }
    
    # Mock the database operations
    mock_task = Task(
        id=1,
        title=task_data["title"],
        description=task_data["description"],
        status=task_data["status"],
        priority=task_data["priority"],
        tags=task_data["tags"],
        due_at=task_data["due_at"],
        remind_at=task_data["remind_at"],
        user_id=task_data["user_id"],
        is_recurring=task_data["is_recurring"],
        recurrence_pattern=task_data["recurrence_pattern"]
    )
    
    mock_db_session.add.return_value = None
    mock_db_session.commit.return_value = None
    mock_db_session.refresh.return_value = None
    mock_db_session.query.return_value.filter.return_value.first.return_value = None
    
    # Act
    result = task_service.create_task_with_metadata(**task_data)
    
    # Assert
    assert result.title == task_data["title"]
    assert result.description == task_data["description"]
    assert result.priority == task_data["priority"]
    assert result.tags == task_data["tags"]
    assert result.due_at == task_data["due_at"]
    assert result.remind_at == task_data["remind_at"]
    assert result.user_id == task_data["user_id"]
    mock_db_session.add.assert_called_once()
    mock_db_session.commit.assert_called_once()


def test_update_task_with_metadata_success(task_service, mock_db_session):
    """Test successful update of a task with metadata."""
    # Arrange
    existing_task = Task(
        id=1,
        title="Old Title",
        description="Old Description",
        status="pending",
        priority="medium",
        tags=["old", "tag"],
        due_at=datetime(2023, 11, 30),
        remind_at=datetime(2023, 11, 29),
        user_id="user123",
        is_recurring=False,
        recurrence_pattern=None
    )
    
    mock_db_session.query.return_value.filter.return_value.first.return_value = existing_task
    
    # Act
    updated_task = task_service.update_task_with_metadata(
        task_id=1,
        title="New Title",
        description="New Description",
        status="in_progress",
        priority="high",
        tags=["new", "tags"],
        due_at=datetime(2023, 12, 31),
        remind_at=datetime(2023, 12, 30),
        is_recurring=True,
        recurrence_pattern="daily"
    )
    
    # Assert
    assert updated_task.title == "New Title"
    assert updated_task.description == "New Description"
    assert updated_task.status == "in_progress"
    assert updated_task.priority == "high"
    assert updated_task.tags == ["new", "tags"]
    assert updated_task.due_at == datetime(2023, 12, 31)
    assert updated_task.remind_at == datetime(2023, 12, 30)
    assert updated_task.is_recurring is True
    assert updated_task.recurrence_pattern == "daily"


def test_filter_tasks_by_priority(task_service, mock_db_session):
    """Test filtering tasks by priority."""
    # Arrange
    mock_query = Mock()
    mock_db_session.query.return_value.filter.return_value = mock_query
    mock_query.all.return_value = [
        Task(id=1, title="Task 1", priority="high", user_id="user123"),
        Task(id=2, title="Task 2", priority="high", user_id="user123")
    ]
    
    # Act
    result = task_service.filter_tasks_by_priority("user123", "high")
    
    # Assert
    assert len(result) == 2
    assert all(task.priority == "high" for task in result)
    mock_db_session.query.assert_called_once()


def test_filter_tasks_by_status(task_service, mock_db_session):
    """Test filtering tasks by status."""
    # Arrange
    mock_query = Mock()
    mock_db_session.query.return_value.filter.return_value = mock_query
    mock_query.all.return_value = [
        Task(id=1, title="Task 1", status="completed", user_id="user123")
    ]
    
    # Act
    result = task_service.filter_tasks_by_status("user123", "completed")
    
    # Assert
    assert len(result) == 1
    assert result[0].status == "completed"


def test_filter_tasks_by_tags(task_service, mock_db_session):
    """Test filtering tasks by tags."""
    # Arrange
    mock_query = Mock()
    mock_db_session.query.return_value.filter.return_value = mock_query
    mock_query.all.return_value = [
        Task(id=1, title="Task 1", tags=["work", "urgent"], user_id="user123")
    ]
    
    # Act
    result = task_service.filter_tasks_by_tags("user123", "work")
    
    # Assert
    assert len(result) == 1
    assert "work" in result[0].tags


def test_filter_tasks_by_due_date_range(task_service, mock_db_session):
    """Test filtering tasks by due date range."""
    # Arrange
    start_date = datetime(2023, 1, 1)
    end_date = datetime(2023, 12, 31)
    
    mock_query = Mock()
    mock_db_session.query.return_value.filter.return_value = mock_query
    mock_query.filter.return_value = mock_query
    mock_query.all.return_value = [
        Task(id=1, title="Task 1", due_at=datetime(2023, 6, 15), user_id="user123")
    ]
    
    # Act
    result = task_service.filter_tasks_by_due_date_range("user123", start_date, end_date)
    
    # Assert
    assert len(result) == 1
    assert result[0].due_at == datetime(2023, 6, 15)


def test_sort_tasks_by_due_date(task_service, mock_db_session):
    """Test sorting tasks by due date."""
    # Arrange
    mock_query = Mock()
    mock_db_session.query.return_value.filter.return_value = mock_query
    mock_query.order_by.return_value = mock_query
    mock_query.all.return_value = [
        Task(id=1, title="Task 1", due_at=datetime(2023, 1, 15), user_id="user123"),
        Task(id=2, title="Task 2", due_at=datetime(2023, 2, 15), user_id="user123")
    ]
    
    # Act
    result = task_service.sort_tasks_by_due_date("user123", ascending=True)
    
    # Assert
    assert len(result) == 2
    # Check that the first task has an earlier due date than the second
    assert result[0].due_at < result[1].due_at


def test_sort_tasks_by_priority(task_service, mock_db_session):
    """Test sorting tasks by priority."""
    # Arrange
    mock_query = Mock()
    mock_db_session.query.return_value.filter.return_value = mock_query
    mock_query.order_by.return_value = mock_query
    mock_query.all.return_value = [
        Task(id=1, title="Task 1", priority="high", user_id="user123"),
        Task(id=2, title="Task 2", priority="medium", user_id="user123"),
        Task(id=3, title="Task 3", priority="low", user_id="user123")
    ]
    
    # Act
    result = task_service.sort_tasks_by_priority("user123")
    
    # Assert
    assert len(result) == 3
    # High priority should come first
    assert result[0].priority == "high"
    assert result[1].priority == "medium"
    assert result[2].priority == "low"


def test_sort_tasks_alphabetically(task_service, mock_db_session):
    """Test sorting tasks alphabetically."""
    # Arrange
    mock_query = Mock()
    mock_db_session.query.return_value.filter.return_value = mock_query
    mock_query.order_by.return_value = mock_query
    mock_query.all.return_value = [
        Task(id=1, title="Alpha Task", user_id="user123"),
        Task(id=2, title="Beta Task", user_id="user123"),
        Task(id=3, title="Gamma Task", user_id="user123")
    ]
    
    # Act
    result = task_service.sort_tasks_alphabetically("user123", ascending=True)
    
    # Assert
    assert len(result) == 3
    assert result[0].title == "Alpha Task"
    assert result[1].title == "Beta Task"
    assert result[2].title == "Gamma Task"


def test_search_tasks(task_service, mock_db_session):
    """Test searching tasks by content, tags, or metadata."""
    # Arrange
    mock_query = Mock()
    mock_db_session.query.return_value.filter.return_value = mock_query
    mock_query.union.return_value.all.return_value = [
        Task(id=1, title="Search Result", user_id="user123")
    ]
    
    # Act
    result = task_service.search_tasks("user123", "Search")
    
    # Assert
    assert len(result) == 1
    assert result[0].title == "Search Result"