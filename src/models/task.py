"""Task model for the Todo application."""

from dataclasses import dataclass, field
from datetime import datetime
from typing import Any


@dataclass
class Task:
    """
    Represents a single task item.

    Attributes:
        id: Unique identifier (auto-assigned)
        title: Task title (1-200 chars, required)
        description: Task description (0-1000 chars, optional)
        completed: Whether task is marked complete (default False)
        created_at: Timestamp when task was created
        updated_at: Timestamp when task was last modified
    """

    id: int
    title: str
    description: str | None
    completed: bool = False
    created_at: datetime = field(default_factory=datetime.now)
    updated_at: datetime = field(default_factory=datetime.now)

    def __post_init__(self) -> None:
        """Validate and normalize fields after initialization."""
        # Validate and trim title
        if not isinstance(self.title, str):
            raise ValueError("Title must be a string")
        self.title = self.title.strip()
        if not self.title or len(self.title) == 0:
            raise ValueError("Title must be 1-200 characters and non-empty")
        if len(self.title) > 200:
            raise ValueError("Title must be 1-200 characters and non-empty")

        # Validate and trim description
        if self.description is not None:
            if not isinstance(self.description, str):
                raise ValueError("Description must be a string or None")
            self.description = self.description.strip()
            if len(self.description) > 1000:
                raise ValueError("Description must be max 1000 characters")
            # Convert empty string to None
            if self.description == "":
                self.description = None

        # Validate completed is boolean
        if not isinstance(self.completed, bool):
            raise ValueError("Completed must be True or False")

        # Ensure updated_at >= created_at
        if self.updated_at < self.created_at:
            self.updated_at = self.created_at

    def to_dict(self) -> dict[str, Any]:
        """Convert task to dictionary for display."""
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "completed": self.completed,
            "created_at": self.created_at,
            "updated_at": self.updated_at,
        }

    def update(
        self, title: str | None = None, description: str | None = None
    ) -> None:
        """
        Update task fields and refresh updated_at.

        Args:
            title: New title (None to skip)
            description: New description (None to skip)

        Raises:
            ValueError: If validation fails
        """
        updated = False

        if title is not None:
            title = title.strip()
            if not title or len(title) == 0:
                raise ValueError("Title must be 1-200 characters and non-empty")
            if len(title) > 200:
                raise ValueError("Title must be 1-200 characters and non-empty")
            self.title = title
            updated = True

        if description is not None:
            description = description.strip()
            if len(description) > 1000:
                raise ValueError("Description must be max 1000 characters")
            # Convert empty string to None
            if description == "":
                description = None
            self.description = description
            updated = True

        if updated:
            self.updated_at = datetime.now()

    def mark_complete(self) -> None:
        """Mark task as complete and update timestamp."""
        self.completed = True
        self.updated_at = datetime.now()

    def mark_incomplete(self) -> None:
        """Mark task as incomplete and update timestamp."""
        self.completed = False
        self.updated_at = datetime.now()

    def toggle_completion(self) -> None:
        """Toggle completion status and update timestamp."""
        self.completed = not self.completed
        self.updated_at = datetime.now()

