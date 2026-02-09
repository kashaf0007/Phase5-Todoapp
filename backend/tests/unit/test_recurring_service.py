import pytest
from unittest.mock import Mock, MagicMock
from datetime import datetime, timedelta

from models.recurring_task import RecurringTaskPattern
from services.recurring_service import RecurringTaskService


@pytest.fixture
def mock_db_session():
    """Mock database session for testing."""
    session = Mock()
    return session


@pytest.fixture
def recurring_service(mock_db_session):
    """Create a RecurringTaskService instance with mocked dependencies."""
    return RecurringTaskService(mock_db_session)


def test_create_pattern_success(recurring_service, mock_db_session):
    """Test successful creation of a recurring task pattern."""
    # Arrange
    task_id = 1
    pattern_type = "daily"
    interval = 1
    ends_on = datetime(2023, 12, 31)
    occurrences = 10
    exceptions = ["2023-12-25", "2024-01-01"]
    
    # Mock the database operations
    mock_pattern = RecurringTaskPattern(
        id=1,
        task_id=task_id,
        pattern_type=pattern_type,
        interval=interval,
        ends_on=ends_on,
        occurrences=occurrences,
        exceptions=str(exceptions)
    )
    
    mock_db_session.add.return_value = None
    mock_db_session.commit.return_value = None
    mock_db_session.refresh.return_value = None
    
    # Act
    result = recurring_service.create_pattern(
        task_id=task_id,
        pattern_type=pattern_type,
        interval=interval,
        ends_on=ends_on,
        occurrences=occurrences,
        exceptions=exceptions
    )
    
    # Assert
    assert result.task_id == task_id
    assert result.pattern_type == pattern_type
    assert result.interval == interval
    assert result.ends_on == ends_on
    assert result.occurrences == occurrences
    mock_db_session.add.assert_called_once()


def test_update_pattern_success(recurring_service, mock_db_session):
    """Test successful update of a recurring task pattern."""
    # Arrange
    existing_pattern = RecurringTaskPattern(
        id=1,
        task_id=1,
        pattern_type="daily",
        interval=1,
        ends_on=datetime(2023, 12, 31),
        occurrences=10,
        exceptions="['2023-12-25']"
    )
    
    mock_db_session.query.return_value.filter.return_value.first.return_value = existing_pattern
    
    # Act
    updated_pattern = recurring_service.update_pattern(
        pattern_id=1,
        pattern_type="weekly",
        interval=2,
        ends_on=datetime(2024, 12, 31)
    )
    
    # Assert
    assert updated_pattern.pattern_type == "weekly"
    assert updated_pattern.interval == 2
    assert updated_pattern.ends_on == datetime(2024, 12, 31)


def test_calculate_next_occurrence_daily(recurring_service):
    """Test calculating next occurrence for daily pattern."""
    # Arrange
    pattern_type = "daily"
    last_occurrence = datetime(2023, 1, 1, 10, 0, 0)
    interval = 1
    
    # Act
    next_occurrence = recurring_service.calculate_next_occurrence(
        pattern_type=pattern_type,
        last_occurrence=last_occurrence,
        interval=interval
    )
    
    # Assert
    expected_date = datetime(2023, 1, 2, 10, 0, 0)
    assert next_occurrence == expected_date


def test_calculate_next_occurrence_weekly(recurring_service):
    """Test calculating next occurrence for weekly pattern."""
    # Arrange
    pattern_type = "weekly"
    last_occurrence = datetime(2023, 1, 1, 10, 0, 0)
    interval = 1
    
    # Act
    next_occurrence = recurring_service.calculate_next_occurrence(
        pattern_type=pattern_type,
        last_occurrence=last_occurrence,
        interval=interval
    )
    
    # Assert
    expected_date = datetime(2023, 1, 8, 10, 0, 0)
    assert next_occurrence == expected_date


def test_calculate_next_occurrence_monthly(recurring_service):
    """Test calculating next occurrence for monthly pattern."""
    # Arrange
    pattern_type = "monthly"
    last_occurrence = datetime(2023, 1, 15, 10, 0, 0)
    interval = 1
    
    # Act
    next_occurrence = recurring_service.calculate_next_occurrence(
        pattern_type=pattern_type,
        last_occurrence=last_occurrence,
        interval=interval
    )
    
    # Assert
    expected_date = datetime(2023, 2, 15, 10, 0, 0)
    assert next_occurrence == expected_date


def test_calculate_next_occurrence_with_exceptions(recurring_service):
    """Test calculating next occurrence with exceptions."""
    # Arrange
    pattern_type = "daily"
    last_occurrence = datetime(2023, 12, 24, 10, 0, 0)  # Day before Christmas
    interval = 1
    exceptions = ["2023-12-25"]  # Christmas is an exception
    
    # Act
    next_occurrence = recurring_service.calculate_next_occurrence(
        pattern_type=pattern_type,
        last_occurrence=last_occurrence,
        interval=interval,
        exceptions=exceptions
    )
    
    # Assert
    # Should skip Christmas and go to the next day
    expected_date = datetime(2023, 12, 26, 10, 0, 0)
    assert next_occurrence == expected_date