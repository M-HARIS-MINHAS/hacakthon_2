"""Repository for in-memory task storage."""

from typing import Optional

from src.models.task import Task


class TaskRepository:
    """In-memory repository for task storage and CRUD operations."""

    def __init__(self) -> None:
        """Initialize repository with empty task storage."""
        self._tasks: dict[int, Task] = {}
        self._next_id: int = 1

    def add_task(self, title: str, description: str | None = None) -> Task:
        """
        Add a new task to the repository.

        Args:
            title: Task title (1-200 chars, required)
            description: Task description (0-1000 chars, optional)

        Returns:
            Task: The created task with auto-assigned ID

        Raises:
            ValueError: If title validation fails
        """
        # Create task with auto-incremented ID
        task = Task(
            id=self._next_id,
            title=title,
            description=description,
            completed=False,
        )
        self._tasks[task.id] = task
        self._next_id += 1
        return task

    def get_task_by_id(self, task_id: int) -> Optional[Task]:
        """
        Retrieve a task by its ID.

        Args:
            task_id: The task ID to retrieve

        Returns:
            Task if found, None otherwise
        """
        return self._tasks.get(task_id)

    def get_all_tasks(self) -> list[Task]:
        """
        Get all tasks in creation order (by ID).

        Returns:
            List of all tasks sorted by ID
        """
        return sorted(self._tasks.values(), key=lambda t: t.id)

    def update_task(self, task_id: int, task: Task) -> None:
        """
        Update an existing task in the repository.

        Args:
            task_id: The ID of the task to update
            task: The updated task object

        Raises:
            ValueError: If task not found
        """
        if task_id not in self._tasks:
            raise ValueError(f"Task {task_id} not found")
        self._tasks[task_id] = task

    def delete_task(self, task_id: int) -> None:
        """
        Delete a task from the repository.

        Args:
            task_id: The ID of the task to delete

        Raises:
            ValueError: If task not found
        """
        if task_id not in self._tasks:
            raise ValueError(f"Task {task_id} not found")
        del self._tasks[task_id]

