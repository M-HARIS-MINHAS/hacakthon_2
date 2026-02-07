"""Service layer for task business logic."""

from src.models.task import Task
from src.repository.task_repository import TaskRepository


class TaskService:
    """Service for task business logic and validation."""

    def __init__(self, repository: TaskRepository) -> None:
        """
        Initialize TaskService with repository dependency.

        Args:
            repository: TaskRepository instance for data access
        """
        self.repository = repository

    def add_task(self, title: str, description: str | None = None) -> Task:
        """
        Add a new task with validation.

        Args:
            title: Task title (1-200 chars, required)
            description: Task description (0-1000 chars, optional)

        Returns:
            Task: The created task

        Raises:
            ValueError: If validation fails
        """
        # Validate title
        title = title.strip()
        if not title or len(title) == 0:
            raise ValueError("Title must be 1-200 characters and non-empty")
        if len(title) > 200:
            raise ValueError("Title must be 1-200 characters and non-empty")

        # Validate description
        if description is not None:
            description = description.strip()
            if len(description) > 1000:
                raise ValueError("Description must be max 1000 characters")
            if description == "":
                description = None

        return self.repository.add_task(title, description)

    def list_tasks(self) -> list[Task]:
        """
        Get all tasks.

        Returns:
            List of all tasks in creation order
        """
        return self.repository.get_all_tasks()

    def get_task_by_id(self, task_id: int) -> Task:
        """
        Get a task by ID.

        Args:
            task_id: The task ID

        Returns:
            Task: The task

        Raises:
            ValueError: If task not found
        """
        task = self.repository.get_task_by_id(task_id)
        if task is None:
            raise ValueError(f"Task {task_id} not found")
        return task

    def mark_complete(self, task_id: int) -> Task:
        """
        Toggle task completion status.

        Args:
            task_id: The task ID

        Returns:
            Task: The updated task

        Raises:
            ValueError: If task not found
        """
        task = self.get_task_by_id(task_id)
        task.toggle_completion()
        self.repository.update_task(task_id, task)
        return task

    def update_task(
        self,
        task_id: int,
        title: str | None = None,
        description: str | None = None,
    ) -> Task:
        """
        Update task title and/or description.

        Args:
            task_id: The task ID
            title: New title (None to skip)
            description: New description (None to skip)

        Returns:
            Task: The updated task

        Raises:
            ValueError: If task not found or validation fails
        """
        task = self.get_task_by_id(task_id)

        # Check if at least one field is provided
        if title is None and description is None:
            raise ValueError("No changes provided. Update at least one field.")

        task.update(title=title, description=description)
        self.repository.update_task(task_id, task)
        return task

    def delete_task(self, task_id: int) -> None:
        """
        Delete a task.

        Args:
            task_id: The task ID

        Raises:
            ValueError: If task not found
        """
        # Verify task exists
        self.get_task_by_id(task_id)
        self.repository.delete_task(task_id)

