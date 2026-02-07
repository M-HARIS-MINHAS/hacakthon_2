"""Unit tests for CLI interface."""

import pytest
from unittest.mock import Mock, patch

from src.cli.console import Console
from src.models.task import Task
from src.repository.task_repository import TaskRepository
from src.services.task_service import TaskService


class TestConsole:
    """Test suite for Console CLI."""

    @pytest.fixture
    def console(self) -> Console:
        """Create Console instance for testing."""
        repo = TaskRepository()
        service = TaskService(repo)
        return Console(service)

    @patch("builtins.input", side_effect=["Buy groceries", "Milk, eggs"])
    @patch("builtins.print")
    def test_handle_add_task_valid(self, mock_print: Mock, mock_input: Mock, console: Console) -> None:
        """Test add task with valid input."""
        console.handle_add_task()

        # Verify task was created
        tasks = console.task_service.list_tasks()
        assert len(tasks) == 1
        assert tasks[0].title == "Buy groceries"
        assert tasks[0].description == "Milk, eggs"

        # Verify success message was printed
        assert any("Task created" in str(call) for call in mock_print.call_args_list)

    @patch("builtins.input", side_effect=["", "Description"])
    @patch("builtins.print")
    def test_handle_add_task_invalid_empty_title(self, mock_print: Mock, mock_input: Mock, console: Console) -> None:
        """Test add task with empty title."""
        console.handle_add_task()

        # Verify no task was created
        tasks = console.task_service.list_tasks()
        assert len(tasks) == 0

        # Verify error message was printed
        assert any("Error" in str(call) for call in mock_print.call_args_list)

    @patch("builtins.print")
    def test_handle_list_tasks_empty(self, mock_print: Mock, console: Console) -> None:
        """Test list tasks when empty."""
        console.handle_list_tasks()

        # Verify empty message was printed
        assert any("No tasks yet" in str(call) for call in mock_print.call_args_list)

    @patch("builtins.print")
    def test_handle_list_tasks_with_tasks(self, mock_print: Mock, console: Console) -> None:
        """Test list tasks with existing tasks."""
        console.task_service.add_task("Task 1", "Desc 1")
        console.task_service.add_task("Task 2")

        console.handle_list_tasks()

        # Verify table was printed
        assert any("ID" in str(call) for call in mock_print.call_args_list)

    @patch("builtins.input", return_value="1")
    @patch("builtins.print")
    def test_handle_mark_complete_valid(self, mock_print: Mock, mock_input: Mock, console: Console) -> None:
        """Test mark complete with valid ID."""
        task = console.task_service.add_task("Test task")
        assert task.completed is False

        console.handle_mark_complete()

        # Verify task was marked complete
        updated = console.task_service.get_task_by_id(task.id)
        assert updated.completed is True

    @patch("builtins.input", return_value="999")
    @patch("builtins.print")
    def test_handle_mark_complete_invalid_id(self, mock_print: Mock, mock_input: Mock, console: Console) -> None:
        """Test mark complete with invalid ID."""
        console.handle_mark_complete()

        # Verify error message was printed
        assert any("Error" in str(call) or "not found" in str(call) for call in mock_print.call_args_list)

    @patch("builtins.input", side_effect=["1", "New title", ""])
    @patch("builtins.print")
    def test_handle_update_task_title(self, mock_print: Mock, mock_input: Mock, console: Console) -> None:
        """Test update task title."""
        task = console.task_service.add_task("Old title", "Desc")
        console.handle_update_task()

        # Verify task was updated
        updated = console.task_service.get_task_by_id(task.id)
        assert updated.title == "New title"
        assert updated.description == "Desc"

    @patch("builtins.input", side_effect=["1", "", ""])
    @patch("builtins.print")
    def test_handle_update_task_no_changes(self, mock_print: Mock, mock_input: Mock, console: Console) -> None:
        """Test update task with no changes."""
        console.task_service.add_task("Test", "Desc")
        console.handle_update_task()

        # Verify error message was printed
        assert any("Error" in str(call) or "No changes" in str(call) for call in mock_print.call_args_list)

    @patch("builtins.input", side_effect=["1", "yes"])
    @patch("builtins.print")
    def test_handle_delete_task_with_confirmation(self, mock_print: Mock, mock_input: Mock, console: Console) -> None:
        """Test delete task with confirmation."""
        task = console.task_service.add_task("To delete")
        console.handle_delete_task()

        # Verify task was deleted
        with pytest.raises(ValueError):
            console.task_service.get_task_by_id(task.id)

    @patch("builtins.input", side_effect=["1", "no"])
    @patch("builtins.print")
    def test_handle_delete_task_cancelled(self, mock_print: Mock, mock_input: Mock, console: Console) -> None:
        """Test delete task cancelled."""
        task = console.task_service.add_task("To keep")
        console.handle_delete_task()

        # Verify task still exists
        assert console.task_service.get_task_by_id(task.id) is not None

    @patch("builtins.print")
    def test_display_help(self, mock_print: Mock, console: Console) -> None:
        """Test help display."""
        console.display_help()
        assert mock_print.called

    @patch("builtins.print")
    def test_display_welcome(self, mock_print: Mock, console: Console) -> None:
        """Test welcome message."""
        console.display_welcome()
        assert mock_print.called

    @patch("builtins.print")
    def test_display_goodbye(self, mock_print: Mock, console: Console) -> None:
        """Test goodbye message."""
        console.display_goodbye()
        assert mock_print.called

