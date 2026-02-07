"""Unit tests for TaskRepository."""

import pytest

from src.models.task import Task
from src.repository.task_repository import TaskRepository


class TestTaskRepository:
    """Test suite for TaskRepository."""

    @pytest.fixture
    def repo(self) -> TaskRepository:
        """Fresh repository for each test."""
        return TaskRepository()

    def test_add_task_single(self, repo: TaskRepository) -> None:
        """Add single task to repository."""
        task = repo.add_task("Buy milk")
        assert task.id == 1
        assert task.title == "Buy milk"
        assert task.description is None
        assert task.completed is False

    def test_add_task_multiple(self, repo: TaskRepository) -> None:
        """Add multiple tasks."""
        task1 = repo.add_task("Task 1")
        task2 = repo.add_task("Task 2")
        task3 = repo.add_task("Task 3")

        assert task1.id == 1
        assert task2.id == 2
        assert task3.id == 3

    def test_add_task_returns_task_with_id(self, repo: TaskRepository) -> None:
        """Added task has assigned ID."""
        task = repo.add_task("Test task")
        assert task.id == 1
        assert isinstance(task.id, int)

    def test_get_task_by_id(self, repo: TaskRepository) -> None:
        """Retrieve task by ID."""
        added_task = repo.add_task("Test task")
        retrieved_task = repo.get_task_by_id(added_task.id)

        assert retrieved_task is not None
        assert retrieved_task.id == added_task.id
        assert retrieved_task.title == "Test task"

    def test_get_task_not_found(self, repo: TaskRepository) -> None:
        """Retrieving non-existent task returns None."""
        task = repo.get_task_by_id(999)
        assert task is None

    def test_get_all_tasks_empty(self, repo: TaskRepository) -> None:
        """Empty repository returns empty list."""
        tasks = repo.get_all_tasks()
        assert tasks == []

    def test_get_all_tasks_multiple(self, repo: TaskRepository) -> None:
        """Get all tasks returns in creation order."""
        task1 = repo.add_task("First")
        task2 = repo.add_task("Second")
        task3 = repo.add_task("Third")

        all_tasks = repo.get_all_tasks()
        assert len(all_tasks) == 3
        assert all_tasks[0].id == 1
        assert all_tasks[1].id == 2
        assert all_tasks[2].id == 3

    def test_update_task_title(self, repo: TaskRepository) -> None:
        """Update task title."""
        task = repo.add_task("Original title")
        task.update(title="New title")
        repo.update_task(task.id, task)

        updated = repo.get_task_by_id(task.id)
        assert updated is not None
        assert updated.title == "New title"

    def test_update_task_description(self, repo: TaskRepository) -> None:
        """Update task description."""
        task = repo.add_task("Test", description="Old desc")
        task.update(description="New desc")
        repo.update_task(task.id, task)

        updated = repo.get_task_by_id(task.id)
        assert updated is not None
        assert updated.description == "New desc"

    def test_update_task_not_found(self, repo: TaskRepository) -> None:
        """Updating non-existent task raises error."""
        task = Task(id=999, title="Test", description=None)
        with pytest.raises(ValueError, match="Task 999 not found"):
            repo.update_task(999, task)

    def test_delete_task(self, repo: TaskRepository) -> None:
        """Delete task removes from repository."""
        task = repo.add_task("To delete")
        assert repo.get_task_by_id(task.id) is not None

        repo.delete_task(task.id)
        assert repo.get_task_by_id(task.id) is None
        assert len(repo.get_all_tasks()) == 0

    def test_delete_task_not_found(self, repo: TaskRepository) -> None:
        """Deleting non-existent task raises error."""
        with pytest.raises(ValueError, match="Task 999 not found"):
            repo.delete_task(999)

    def test_task_id_auto_increment(self, repo: TaskRepository) -> None:
        """Task IDs never reused even after deletion."""
        task1 = repo.add_task("First")
        assert task1.id == 1

        repo.delete_task(task1.id)

        task2 = repo.add_task("Second")
        assert task2.id == 2  # Not 1, even though 1 was deleted

    def test_repository_isolation(self) -> None:
        """Multiple repositories are independent."""
        repo1 = TaskRepository()
        repo2 = TaskRepository()

        task1 = repo1.add_task("Repo1 task")
        task2 = repo2.add_task("Repo2 task")

        assert len(repo1.get_all_tasks()) == 1
        assert len(repo2.get_all_tasks()) == 1
        assert repo1.get_task_by_id(task1.id) is not None
        assert repo2.get_task_by_id(task2.id) is not None
        assert repo1.get_task_by_id(task2.id) is None
        assert repo2.get_task_by_id(task1.id) is None

