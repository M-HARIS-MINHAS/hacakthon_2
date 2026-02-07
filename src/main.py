"""Main entry point for the Todo application."""

import sys
from pathlib import Path

# Add project root to Python path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from src.cli.console import Console
from src.repository.task_repository import TaskRepository
from src.services.task_service import TaskService


def main() -> None:
    """Initialize and run the Todo application."""
    # Initialize dependencies with dependency injection
    repository = TaskRepository()
    service = TaskService(repository)
    console = Console(service)

    # Run the CLI
    console.run()


if __name__ == "__main__":
    main()

