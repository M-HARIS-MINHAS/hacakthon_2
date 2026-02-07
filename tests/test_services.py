"""Unit tests for TaskService."""

import pytest

from src.models.task import Task
from src.repository.task_repository import TaskRepository
from src.services.task_service import TaskService


class TestTaskService:
    """Test suite for TaskService."""

    @pytest.fixture
    def service(self) -> TaskService:
        """Fresh service for each test."""
        repo = TaskRepository()
        return TaskService(repo)

    def test_add_task_valid(self, service: TaskService) -> None:
        """Add valid task."""
        task = service.add_task("Buy groceries", "Milk, eggs")
        assert task.id == 1
        assert task.title == "Buy groceries"
        assert task.description == "Milk, eggs"
        assert task.completed is False

    def test_add_task_invalid_title_empty(self, service: TaskService) -> None:
        """Add task with empty title raises ValueError."""
        with pytest.raises(ValueError, match="Title must be 1-200 characters"):
            service.add_task("", "Description")

    def test_add_task_invalid_title_long(self, service: TaskService) -> None:
        """Add task with >200 char title raises ValueError."""
        long_title = "a" * 201
        with pytest.raises(ValueError, match="Title must be 1-200 characters"):
            service.add_task(long_title, "Description")

    def test_add_task_invalid_description_long(
        self, service: TaskService
    ) -> None:
        """Add task with >1000 char description raises ValueError."""
        long_desc = "a" * 1001
        with pytest.raises(ValueError, match="Description must be max 1000"):
            service.add_task("Title", long_desc)

    def test_add_task_trims_whitespace(self, service: TaskService) -> None:
        """Whitespace trimmed from input."""
        task = service.add_task("  Buy groceries  ", "  Milk, eggs  ")
        assert task.title == "Buy groceries"
        assert task.description == "Milk, eggs"

    def test_list_tasks_empty(self, service: TaskService) -> None:
        """List tasks when none exist returns empty list."""
        tasks = service.list_tasks()
        assert tasks == []

    def test_list_tasks_multiple(self, service: TaskService) -> None:
        """List tasks returns all tasks in order."""
        service.add_task("Task 1")
        service.add_task("Task 2")
        service.add_task("Task 3")

        tasks = service.list_tasks()
        assert len(tasks) == 3
        assert tasks[0].title == "Task 1"
        assert tasks[1].title == "Task 2"
        assert tasks[2].title == "Task 3"

    def test_get_task_by_id_found(self, service: TaskService) -> None:
        """Get task by valid ID returns task."""
        added_task = service.add_task("Test task")
        task = service.get_task_by_id(added_task.id)

        assert task is not None
        assert task.id == added_task.id
        assert task.title == "Test task"

    def test_get_task_by_id_not_found(self, service: TaskService) -> None:
        """Get task by invalid ID raises error."""
        with pytest.raises(ValueError, match="Task 999 not found"):
            service.get_task_by_id(999)

    def test_mark_task_complete(self, service: TaskService) -> None:
        """Mark task complete succeeds."""
        task = service.add_task("Test task")
        assert task.completed is False

        updated = service.mark_complete(task.id)
        assert updated.completed is True

    def test_mark_task_complete_not_found(self, service: TaskService) -> None:
        """Mark non-existent task raises error."""
        with pytest.raises(ValueError, match="Task 999 not found"):
            service.mark_complete(999)

    def test_update_task_title(self, service: TaskService) -> None:
        """Update task title succeeds."""
        task = service.add_task("Old title", "Description")
        updated = service.update_task(task.id, title="New title")

        assert updated.title == "New title"
        assert updated.description == "Description"

    def test_update_task_no_changes(self, service: TaskService) -> None:
        """Update with no changes raises error."""
        task = service.add_task("Test", "Desc")
        with pytest.raises(ValueError, match="No changes provided"):
            service.update_task(task.id)

    def test_update_task_invalid(self, service: TaskService) -> None:
        """Update with invalid data raises error."""
        task = service.add_task("Test", "Desc")
        with pytest.raises(ValueError):
            service.update_task(task.id, title="")

    def test_delete_task(self, service: TaskService) -> None:
        """Delete task succeeds."""
        task = service.add_task("To delete")
        service.delete_task(task.id)

        with pytest.raises(ValueError, match="Task.*not found"):
            service.get_task_by_id(task.id)

    def test_delete_task_not_found(self, service: TaskService) -> None:
        """Delete non-existent task raises error."""
        with pytest.raises(ValueError, match="Task 999 not found"):
            service.delete_task(999)

