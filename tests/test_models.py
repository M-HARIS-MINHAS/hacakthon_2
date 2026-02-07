"""Unit tests for Task model."""

import pytest
from datetime import datetime

from src.models.task import Task


class TestTaskModel:
    """Test suite for Task model."""

    def test_task_creation_with_required_fields(self) -> None:
        """Task created with only required fields."""
        task = Task(id=1, title="Buy groceries", description=None)
        assert task.id == 1
        assert task.title == "Buy groceries"
        assert task.description is None
        assert task.completed is False
        assert isinstance(task.created_at, datetime)
        assert isinstance(task.updated_at, datetime)

    def test_task_creation_with_all_fields(self) -> None:
        """Task created with title and description."""
        task = Task(
            id=1, title="Buy groceries", description="Milk, eggs, bread"
        )
        assert task.title == "Buy groceries"
        assert task.description == "Milk, eggs, bread"
        assert task.completed is False

    def test_title_validation_empty(self) -> None:
        """Empty title raises ValueError."""
        with pytest.raises(ValueError, match="Title must be 1-200 characters"):
            Task(id=1, title="", description=None)

        with pytest.raises(ValueError, match="Title must be 1-200 characters"):
            Task(id=1, title="   ", description=None)

    def test_title_validation_too_long(self) -> None:
        """Title >200 chars raises ValueError."""
        long_title = "a" * 201
        with pytest.raises(ValueError, match="Title must be 1-200 characters"):
            Task(id=1, title=long_title, description=None)

    def test_title_whitespace_trimmed(self) -> None:
        """Whitespace trimmed from title."""
        task = Task(id=1, title="  Buy groceries  ", description=None)
        assert task.title == "Buy groceries"

    def test_description_validation_too_long(self) -> None:
        """Description >1000 chars raises ValueError."""
        long_desc = "a" * 1001
        with pytest.raises(ValueError, match="Description must be max 1000"):
            Task(id=1, title="Test", description=long_desc)

    def test_description_empty_string_becomes_none(self) -> None:
        """Empty description string becomes None."""
        task = Task(id=1, title="Test", description="")
        assert task.description is None

    def test_description_whitespace_trimmed(self) -> None:
        """Whitespace trimmed from description."""
        task = Task(id=1, title="Test", description="  Description  ")
        assert task.description == "Description"

    def test_task_toggle_completion(self) -> None:
        """Toggle completion status."""
        task = Task(id=1, title="Test", description=None)
        assert task.completed is False

        task.toggle_completion()
        assert task.completed is True

        task.toggle_completion()
        assert task.completed is False

    def test_task_mark_complete(self) -> None:
        """Mark task complete."""
        task = Task(id=1, title="Test", description=None)
        assert task.completed is False

        task.mark_complete()
        assert task.completed is True

        # Idempotent
        task.mark_complete()
        assert task.completed is True

    def test_task_mark_incomplete(self) -> None:
        """Mark task incomplete."""
        task = Task(id=1, title="Test", description=None, completed=True)
        assert task.completed is True

        task.mark_incomplete()
        assert task.completed is False

        # Idempotent
        task.mark_incomplete()
        assert task.completed is False

    def test_updated_at_refreshed_on_mark_complete(self) -> None:
        """updated_at timestamp updated when completing."""
        task = Task(id=1, title="Test", description=None)
        original_updated = task.updated_at

        import time
        time.sleep(0.01)  # Small delay to ensure timestamp difference

        task.mark_complete()
        assert task.updated_at > original_updated

    def test_task_update_title_only(self) -> None:
        """Update only title field."""
        task = Task(id=1, title="Old title", description="Old desc")
        original_desc = task.description
        original_updated = task.updated_at

        import time
        time.sleep(0.01)

        task.update(title="New title")
        assert task.title == "New title"
        assert task.description == original_desc
        assert task.updated_at > original_updated

    def test_task_update_description_only(self) -> None:
        """Update only description field."""
        task = Task(id=1, title="Test", description="Old desc")
        original_title = task.title
        original_updated = task.updated_at

        import time
        time.sleep(0.01)

        task.update(description="New desc")
        assert task.title == original_title
        assert task.description == "New desc"
        assert task.updated_at > original_updated

    def test_task_created_at_never_changes(self) -> None:
        """created_at immutable."""
        task = Task(id=1, title="Test", description=None)
        original_created = task.created_at

        task.update(title="New title")
        task.mark_complete()
        task.toggle_completion()

        assert task.created_at == original_created

    def test_task_to_dict(self) -> None:
        """Convert task to dictionary."""
        task = Task(id=1, title="Test", description="Desc")
        task_dict = task.to_dict()

        assert task_dict["id"] == 1
        assert task_dict["title"] == "Test"
        assert task_dict["description"] == "Desc"
        assert task_dict["completed"] is False
        assert isinstance(task_dict["created_at"], datetime)
        assert isinstance(task_dict["updated_at"], datetime)

    def test_update_invalid_title_raises_error(self) -> None:
        """Update with invalid title raises ValueError."""
        task = Task(id=1, title="Test", description=None)

        with pytest.raises(ValueError):
            task.update(title="")

        with pytest.raises(ValueError):
            task.update(title="a" * 201)

