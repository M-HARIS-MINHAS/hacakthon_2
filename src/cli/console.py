"""CLI interface for the Todo application."""

from src.models.task import Task
from src.services.task_service import TaskService
from rich.console import Console as RichConsole
from rich.table import Table
from rich.panel import Panel
from rich.text import Text
from rich import box
from rich.markdown import Markdown


class Console:
    """Command-line interface for task management with Rich UI."""

    def __init__(self, task_service: TaskService) -> None:
        """
        Initialize Console with service dependency.

        Args:
            task_service: TaskService instance for business logic
        """
        self.task_service = task_service
        self.rich_console = RichConsole()

    def _print_section_header(self, title: str) -> None:
        """Print a formatted section header using Rich Panel."""
        panel = Panel(title, style="bold magenta", expand=False, border_style="bright_yellow")
        self.rich_console.print(panel)

    def _print_success(self, message: str) -> None:
        """Print a success message."""
        self.rich_console.print(f"\n[green]✓[/green] {message}\n")

    def _print_error(self, message: str, suggestion: str | None = None) -> None:
        """Print an error message with optional suggestion."""
        self.rich_console.print(f"\n[red]❌ Error:[/red] {message}")
        if suggestion:
            self.rich_console.print(f"[yellow]💡 Tip:[/yellow] {suggestion}")
        self.rich_console.print()

    def _print_info(self, message: str) -> None:
        """Print an info message."""
        self.rich_console.print(f"[blue]ℹ️  [/blue]{message}")

    def handle_add_task(self) -> None:
        """Handle 'add' command - create a new task."""
        self._print_section_header("Add New Task")
        
        try:
            print("Enter task details (press Enter after each field):")
            title_input = input("  📝 Title: ").strip()
            
            if not title_input:
                self._print_error(
                    "Title cannot be empty",
                    "Enter a title between 1-200 characters"
                )
                return
            
            desc_input = input("  📄 Description (optional, press Enter to skip): ").strip()
            description: str | None = None if desc_input == "" else desc_input

            task = self.task_service.add_task(title_input, description)

            info = f"[bold green]✓ Task created![/bold green]\n[cyan]ID:[/cyan] {task.id}\n[white]Title:[/white] {task.title}\n[yellow]Description:[/yellow] {task.description or '(none)'}\n[dim]Created:[/dim] {task.created_at.strftime('%Y-%m-%d %H:%M:%S')}"
            self.rich_console.print(Panel(info, title="[bold green]New Task[/bold green]", border_style="green", expand=False))
        except ValueError as e:
            self._print_error(
                str(e),
                "Make sure title is 1-200 characters and description is max 1000 characters"
            )

    def handle_list_tasks(self) -> None:
        """Handle 'list' command - display all tasks."""
        tasks = self.task_service.list_tasks()
        if not tasks:
            msg = '[bold cyan]📋 No tasks yet![/bold cyan]\n[dim]Create your first task with: [bold yellow]> add[/bold yellow][/dim]'
            self.rich_console.print(Panel(msg, border_style="cyan", expand=False))
            return

        self._print_section_header("Your Tasks")
        table = Table(expand=True, box=box.DOUBLE_EDGE, header_style="bold magenta")
        table.add_column("ID", justify="center", style="cyan", width=5)
        table.add_column("Title", style="bold white")
        table.add_column("Description", style="dim white")
        table.add_column("Status", justify="center", style="green")
        table.add_column("Created", style="yellow")
        for t in tasks:
            status = f"[green]✓ Done[/green]" if t.completed else f"[yellow]☐ Todo[/yellow]"
            desc = t.description if t.description else "[dim](none)[/dim]"
            table.add_row(f"{t.id}", t.title, desc, status, t.created_at.strftime('%Y-%m-%d %H:%M:%S'))
        self.rich_console.print(table)
        total = len(tasks)
        completed = sum(1 for t in tasks if t.completed)
        pending = total - completed
        completion_pct = int((completed / total * 100)) if total > 0 else 0
        summary = f"[bold cyan]📊 Summary:[/bold cyan]\n• Total tasks: [white]{total}[/white]\n• Completed: [green]{completed} ({completion_pct}%)[/green]\n• Pending: [yellow]{pending}[/yellow]"
        self.rich_console.print(Panel(summary, border_style="magenta", expand=False))

    def handle_mark_complete(self) -> None:
        """Handle 'complete' command - toggle task completion."""
        self._print_section_header("Toggle Task Completion")
        
        try:
            # Show available tasks first
            tasks = self.task_service.list_tasks()
            if not tasks:
                self._print_error(
                    "No tasks available",
                    "Create a task first with 'add' command"
                )
                return

            self._print_info("Available tasks:")
            for t in tasks:
                status_icon = "[green]✓[/green]" if t.completed else "[yellow]☐[/yellow]"
                self.rich_console.print(f"  {status_icon} [cyan][{t.id}][/cyan] {t.title}")
            print()

            task_id_str = input("  Enter task ID to toggle: ").strip()

            # Validate ID is a positive integer
            try:
                task_id = int(task_id_str)
                if task_id <= 0:
                    self._print_error(
                        "Task ID must be positive",
                        f"Enter a number between 1 and {len(tasks)}"
                    )
                    return
            except ValueError:
                self._print_error(
                    "Invalid task ID format",
                    "Enter a number (e.g., 1, 2, 3)"
                )
                return

            task = self.task_service.mark_complete(task_id)

            text = f"[cyan]Task ID:[/cyan] {task.id}\n[white]Title:[/white] {task.title}\n[bold]{'[green]✓ Completed[/green]' if task.completed else '[yellow]☐ Marked Incomplete[/yellow]'}[/bold]\n[dim]Updated:[/dim] {task.updated_at.strftime('%Y-%m-%d %H:%M:%S')}"
            self.rich_console.print(Panel(text, title="[b cyan]Task Update[/b cyan]", border_style="cyan", expand=False))
        except ValueError as e:
            self._print_error(
                str(e),
                "Use 'list' command to see available task IDs"
            )

    def handle_update_task(self) -> None:
        """Handle 'update' command - modify task."""
        self._print_section_header("Update Task")
        
        try:
            # Show available tasks
            tasks = self.task_service.list_tasks()
            if not tasks:
                self._print_error(
                    "No tasks available",
                    "Create a task first with 'add' command"
                )
                return

            self._print_info("Available tasks:")
            for t in tasks:
                status_icon = "[green]✓[/green]" if t.completed else "[yellow]☐[/yellow]"
                self.rich_console.print(f"  {status_icon} [cyan][{t.id}][/cyan] {t.title}")
            print()

            task_id_str = input("  Enter task ID to update: ").strip()

            try:
                task_id = int(task_id_str)
                if task_id <= 0:
                    self._print_error(
                        "Task ID must be positive",
                        f"Enter a number between 1 and {len(tasks)}"
                    )
                    return
            except ValueError:
                self._print_error(
                    "Invalid task ID format",
                    "Enter a number (e.g., 1, 2, 3)"
                )
                return

            # Get current task
            current_task = self.task_service.get_task_by_id(task_id)

            info_pre = f"[cyan]Current Title:[/cyan] {current_task.title}\n[yellow]Current Description:[/yellow] {current_task.description or '(none)'}"
            self.rich_console.print(Panel(info_pre, title="[magenta]Current Task[/magenta]", border_style="yellow", expand=False))
            print("  Enter new values (press Enter to keep current):")
            new_title_input = input("  📝 New title: ").strip()
            new_desc_input = input("  📄 New description: ").strip()

            # Convert empty strings to None
            new_title_final: str | None = None if new_title_input == "" else new_title_input
            new_description: str | None = None if new_desc_input == "" else new_desc_input

            updated_task = self.task_service.update_task(
                task_id, title=new_title_final, description=new_description
            )

            # Show before/after comparison
            changes = []
            if new_title_final is not None:
                changes.append(f"[cyan]Title changed to:[/cyan] {updated_task.title}")
            if new_description is not None:
                changes.append(f"[yellow]Description changed to:[/yellow] {updated_task.description or '(none)'}")
            info_post = "\n".join([
                f"[bold green]✓ Task #{task_id} updated successfully![/bold green]"
            ] + changes + [
                f"[dim]Updated:[/dim] {updated_task.updated_at.strftime('%Y-%m-%d %H:%M:%S')}"
            ])
            self.rich_console.print(Panel(info_post, title="[bold green]Updated Task[/bold green]", border_style="green", expand=False))
        except ValueError as e:
            self._print_error(
                str(e),
                "Use 'list' command to see available task IDs"
            )

    def handle_delete_task(self) -> None:
        """Handle 'delete' command - remove task."""
        self._print_section_header("Delete Task")
        
        try:
            # Show available tasks
            tasks = self.task_service.list_tasks()
            if not tasks:
                self._print_error(
                    "No tasks available",
                    "Create a task first with 'add' command"
                )
                return

            self._print_info("Available tasks:")
            for t in tasks:
                status_icon = "[green]✓[/green]" if t.completed else "[yellow]☐[/yellow]"
                self.rich_console.print(f"  {status_icon} [cyan][{t.id}][/cyan] {t.title}")
            print()

            task_id_str = input("  Enter task ID to delete: ").strip()

            try:
                task_id = int(task_id_str)
                if task_id <= 0:
                    self._print_error(
                        "Task ID must be positive",
                        f"Enter a number between 1 and {len(tasks)}"
                    )
                    return
            except ValueError:
                self._print_error(
                    "Invalid task ID format",
                    "Enter a number (e.g., 1, 2, 3)"
                )
                return

            # Get task to show details
            task = self.task_service.get_task_by_id(task_id)

            detail = f"[cyan]ID:[/cyan] {task.id}\n[white]Title:[/white] {task.title}\n[yellow]Description:[/yellow] {task.description or '(none)'}\n[bold]{'[green]✓ Completed[/green]' if task.completed else '[yellow]☐ Incomplete[/yellow]'}[/bold]"
            self.rich_console.print(Panel(detail, title="[red]Task to Delete[/red]", border_style="bright_red", expand=False))
            confirmation = input("  ⚠️  Are you sure? Type 'yes' to confirm: ").strip().lower()

            if confirmation == "yes":
                self.task_service.delete_task(task_id)
                remaining = len(self.task_service.list_tasks())
                self.rich_console.print(Panel(f"[red]✓ Deleted:[/red] Task #{task_id}\n[cyan]{remaining}[/cyan] task(s) remaining.", title="[red]Deleted[/red]", border_style="red", expand=False))
            else:
                self.rich_console.print(Panel(f"✗ Deletion cancelled\nTask #{task_id} remains in your list.", border_style="yellow", expand=False))
        except ValueError as e:
            self._print_error(
                str(e),
                "Use 'list' command to see available task IDs"
            )

    def handle_markdown_export(self) -> None:
        """Export all tasks as markdown and display with rich."""
        tasks = self.task_service.list_tasks()
        if not tasks:
            md = '# 📋 Todo List\n\n_No tasks yet..._' 
        else:
            md_lines = ["# 📋 Todo List\n"]
            for t in tasks:
                checkbox = 'x' if t.completed else ' '
                desc = f": {t.description}" if t.description else ''
                md_lines.append(f"- [{'x' if t.completed else ' '}] {t.title}{desc}")
            md = "\n".join(md_lines)
        self.rich_console.print(Markdown(md))

    def display_main_menu(self) -> None:
        """Display the main menu using Rich Table and Panel."""
        tasks = self.task_service.list_tasks()
        total = len(tasks)
        completed = sum(1 for t in tasks if t.completed)
        pending = total - completed

        menu_table = Table(title="📋 [b cyan]MAIN MENU[/b cyan]", show_header=True, header_style="bold green", box=box.DOUBLE_EDGE, expand=True)
        menu_table.add_column("No.", style="bold yellow", width=4, justify="center")
        menu_table.add_column("Option", style="bold white")
        menu_table.add_column("Description", style="dim white")
        menu_table.add_row("1", "Add Task", "Create a new task with title and description")
        menu_table.add_row("2", "View Tasks", "Display all tasks in a formatted table")
        menu_table.add_row("3", "Mark Complete", "Toggle task completion status")
        menu_table.add_row("4", "Update Task", "Modify task title or description")
        menu_table.add_row("5", "Delete Task", "Remove a task (with confirmation)")
        menu_table.add_row("6", "Help", "Show detailed command reference")
        menu_table.add_row("7", "Exit", "Close the application")
        menu_table.add_row("m", "Menu", "Show this main menu anytime")

        status_msg = f"📊 Status: [cyan]{total}[/cyan] total | [green]{completed}[/green] done | [yellow]{pending}[/yellow] pending"
        tip_msg = "💡 Tip: Enter a [b]number (1-7)[/b] or type a [b]command[/b] (add, list, m, etc.)"
        self.rich_console.print(Panel.fit(status_msg, style="bold cyan", border_style="cyan"))
        self.rich_console.print(menu_table)
        self.rich_console.print(Panel(tip_msg, style="magenta", border_style="bright_magenta"))

    def display_help(self) -> None:
        """Display help message as a Rich Table."""
        help_table = Table(title="📚 [b cyan]Available Commands[/b cyan]", show_header=True, header_style="bold blue", box=box.DOUBLE_EDGE, expand=True)
        help_table.add_column("Command", style="green", justify="left")
        help_table.add_column("Aliases", style="yellow")
        help_table.add_column("Description", style="white")
        for cmd, alias, desc in [
            ("add", "a", "Create a new task"),
            ("list", "l", "Show all tasks"),
            ("complete", "c", "Toggle task completion"),
            ("update", "u", "Modify task details"),
            ("delete", "d", "Remove a task"),
            ("help", "h", "Show this help message"),
            ("menu", "m", "Show main menu"),
            ("markdown", "md, mark", "Show/export all tasks as markdown checklist"),
            ("quit", "q, x, exit", "Exit the program")
        ]:
            help_table.add_row(cmd, alias, desc)
        self.rich_console.print(help_table)

    def display_welcome(self) -> None:
        """Display welcome message."""
        print()
        print("┌" + "─" * 58 + "┐")
        print("│" + " " * 58 + "│")
        print("│" + " " * 15 + "✨ Todo Manager - Phase 1 ✨" + " " * 16 + "│")
        print("│" + " " * 58 + "│")
        print("│" + " " * 8 + "Spec-Driven Development with Claude Code" + " " * 10 + "│")
        print("│" + " " * 58 + "│")
        print("│" + " " * 58 + "│")
        print("│" + " " * 10 + "📋 Manage your tasks efficiently" + " " * 16 + "│")
        print("│" + " " * 58 + "│")
        print("│" + " " * 12 + "Type 'help' for commands" + " " * 22 + "│")
        print("│" + " " * 12 + "Type 'quit' to exit" + " " * 26 + "│")
        print("│" + " " * 58 + "│")
        print("└" + "─" * 58 + "┘")
        print()

    def display_goodbye(self) -> None:
        """Display goodbye message."""
        tasks = self.task_service.list_tasks()
        total = len(tasks)
        completed = sum(1 for t in tasks if t.completed)
        
        print()
        print("┌" + "─" * 58 + "┐")
        print("│" + " " * 58 + "│")
        print("│" + " " * 12 + "👋 Thank you for using Todo Manager!" + " " * 12 + "│")
        print("│" + " " * 58 + "│")
        if total > 0:
            print(f"│" + " " * 10 + f"📊 Session Summary: {total} task{'s' if total != 1 else ''}, {completed} completed" + " " * (58 - 42 - len(str(total)) - len(str(completed))) + "│")
        else:
            print("│" + " " * 10 + "📊 No tasks created in this session" + " " * 16 + "│")
        print("│" + " " * 58 + "│")
        print("│" + " " * 20 + "See you next time! 👋" + " " * 18 + "│")
        print("│" + " " * 58 + "│")
        print("└" + "─" * 58 + "┘")
        print()

    def display_unknown_command_error(self, command: str) -> None:
        """Display error for unknown command."""
        self._print_error(
            f"Unknown command '{command}'",
            "Type 'help' or 'h' to see all available commands"
        )
        
        # Suggest similar commands
        valid_commands = ["add", "list", "complete", "update", "delete", "help", "quit"]
        command_lower = command.lower()
        suggestions = [cmd for cmd in valid_commands if cmd.startswith(command_lower[:2])]
        
        if suggestions:
            print(f"  💡 Did you mean: {', '.join(suggestions)}?")
            print()

    def _process_menu_selection(self, selection: str) -> bool:
        """
        Process menu selection (number or command).
        
        Args:
            selection: User input (number 1-7 or command)
            
        Returns:
            True if should continue, False if should exit
        """
        selection = selection.lower().strip()
        
        # Handle numbered menu selections
        menu_map = {
            "1": "add",
            "2": "list",
            "3": "complete",
            "4": "update",
            "5": "delete",
            "6": "help",
            "7": "quit",
        }
        
        # Convert number to command if applicable
        if selection in menu_map:
            selection = menu_map[selection]
        
        # Process commands
        if selection in ["quit", "exit", "q", "x"]:
            self.display_goodbye()
            return False
        elif selection in ["help", "h"]:
            self.display_help()
        elif selection in ["menu", "m"]:
            self.display_main_menu()
        elif selection in ["add", "a"]:
            self.handle_add_task()
        elif selection in ["list", "l"]:
            self.handle_list_tasks()
        elif selection in ["complete", "c"]:
            self.handle_mark_complete()
        elif selection in ["update", "u"]:
            self.handle_update_task()
        elif selection in ["delete", "d"]:
            self.handle_delete_task()
        elif selection in ("markdown", "md", "mark"):
            self.handle_markdown_export()
        else:
            self.display_unknown_command_error(selection)
        
        return True

    def run(self) -> None:
        """Run the main CLI loop."""
        self.display_welcome()
        self.display_main_menu()

        while True:
            try:
                # Enhanced prompt with task count
                tasks = self.task_service.list_tasks()
                task_count = len(tasks)
                completed_count = sum(1 for t in tasks if t.completed)
                
                if task_count > 0:
                    prompt = f"  Select option (1-7) or command > [{task_count} task{'s' if task_count != 1 else ''}, {completed_count} done] "
                else:
                    prompt = "  Select option (1-7) or command > "
                
                command: str = input(prompt).strip()

                if not command:
                    # Show menu again if empty input
                    self.display_main_menu()
                    continue

                command_lower: str = command.lower()

                # Process the selection
                should_continue = self._process_menu_selection(command_lower)
                if not should_continue:
                    break
                
                # Show menu again after command (except for list which shows its own output)
                if command_lower not in ["list", "l", "2"]:
                    print()  # Add spacing
                    # Optionally show menu again for better UX
                    # Uncomment the line below if you want menu to show after each command
                    # self.display_main_menu()
                    
            except KeyboardInterrupt:
                print("\n")
                self.display_goodbye()
                break
            except EOFError:
                print("\n")
                self.display_goodbye()
                break

