# Phase I: Detailed Specifications
## Todo In-Memory Python Console App

**Phase:** I  
**Duration:** Dec 1 - Dec 7, 2025  
**Points:** 100  
**Technology Stack:** Python 3.13+, UV, Claude Code, Spec-Kit Plus  

---

## Overview

Phase I establishes the foundation for the entire Evolution of Todo project. You will build a command-line task management application that demonstrates clean architecture principles, type safety, and spec-driven development—without writing code manually. Instead, you'll write precise specifications that Claude Code will implement.

This phase is intentionally focused on **perfect fundamentals**. The code you write here will be reused and extended throughout all five phases.

---

## Table of Contents

1. [Project Setup](#project-setup)
2. [Architecture](#architecture)
3. [Data Models](#data-models)
4. [Core Features](#core-features)
5. [CLI Interface](#cli-interface)
6. [Testing Strategy](#testing-strategy)
7. [Deliverables](#deliverables)

---

## Project Setup

### Directory Structure

```
todo-phase1/
├── .gitignore
├── .spec-kit/
│   └── config.yaml
├── specs/
│   ├── constitution.md          # (Copy from root)
│   ├── phase1/
│   │   ├── overview.md
│   │   ├── architecture.md
│   │   ├── features/
│   │   │   ├── task-model.md
│   │   │   ├── add-task.md
│   │   │   ├── delete-task.md
│   │   │   ├── update-task.md
│   │   │   ├── view-tasks.md
│   │   │   └── mark-complete.md
│   │   └── api/
│   │       └── cli-commands.md
│   └── specs-history/           # Archive of all specs versions
│       └── [dated folders]
├── src/
│   ├── __init__.py
│   ├── main.py                  # Entry point
│   ├── models/
│   │   ├── __init__.py
│   │   └── task.py              # Task dataclass
│   ├── repository/
│   │   ├── __init__.py
│   │   └── task_repository.py   # In-memory storage
│   ├── services/
│   │   ├── __init__.py
│   │   └── task_service.py      # Business logic
│   └── cli/
│       ├── __init__.py
│       └── console.py           # CLI interface
├── tests/
│   ├── __init__.py
│   ├── test_models.py
│   ├── test_repository.py
│   ├── test_services.py
│   └── test_cli.py
├── pyproject.toml               # UV project config
├── uv.lock
├── CLAUDE.md                    # Claude Code instructions
├── Constitution.md              # Full project constitution (symlink or copy)
└── README.md                    # Setup & running instructions
```

### Python Version & Dependencies

**Python:** 3.13+

**Dependencies (pyproject.toml):**
```toml
[project]
name = "todo-phase1"
version = "0.1.0"
description = "Phase I: Todo In-Memory Console App"
requires-python = ">=3.13"
dependencies = []

[project.optional-dependencies]
dev = [
    "pytest>=7.0",
    "pytest-cov>=4.0",
    "mypy>=1.0",
    "black>=23.0",
    "ruff>=0.1",
]

[tool.mypy]
python_version = "3.13"
strict = true
warn_unused_ignores = true

[tool.pytest.ini_options]
testpaths = ["tests"]
addopts = "--cov=src --cov-report=term-on-exit"
```

### Installation & Running

```bash
# Install UV
curl -LsSf https://astral.sh/uv/install.sh | sh

# Create virtual environment
uv venv

# Activate
source .venv/bin/activate  # Linux/Mac
# or
.venv\Scripts\activate  # Windows

# Install dependencies
uv pip install -e ".[dev]"

# Run the app
python src/main.py

# Run tests
pytest

# Type checking
mypy src/

# Code formatting
black src/
```

---

## Architecture

### Layered Architecture Pattern

The application is organized in four distinct layers, each with a specific responsibility:

```
┌─────────────────────────────────────────────────┐
│  Layer 1: CLI Interface (console.py)            │
│  - User input/output handling                   │
│  - Command parsing and routing                  │
│  - Pretty printing and formatting               │
└──────────────────┬──────────────────────────────┘
                   │ Calls TaskService
┌──────────────────▼──────────────────────────────┐
│  Layer 2: Application Service (task_service.py) │
│  - Business logic and use cases                 │
│  - Input validation and error handling          │
│  - Orchestration of lower layers                │
└──────────────────┬──────────────────────────────┘
                   │ Uses Task Model
┌──────────────────▼──────────────────────────────┐
│  Layer 3: Data Model (models/task.py)           │
│  - Task dataclass definition                    │
│  - Data validation                              │
│  - Type safety                                  │
└──────────────────┬──────────────────────────────┘
                   │ Uses TaskRepository
┌──────────────────▼──────────────────────────────┐
│  Layer 4: Repository (task_repository.py)       │
│  - In-memory task storage                       │
│  - CRUD operations on collection                │
│  - Data persistence logic                       │
└─────────────────────────────────────────────────┘
```

### Dependency Injection Pattern

All dependencies are **injected** rather than created internally:

```python
# ❌ BAD: Creates dependency internally
class TaskService:
    def __init__(self):
        self.repository = TaskRepository()  # Tightly coupled

# ✅ GOOD: Receives dependency as parameter
class TaskService:
    def __init__(self, repository: TaskRepository):
        self.repository = repository  # Loosely coupled, testable
```

### Single Responsibility Principle

Each class/function has **one reason to change**:

| Component | Responsibility |
|-----------|-----------------|
| `Task` | Represent a task with its properties |
| `TaskRepository` | Store and retrieve tasks from memory |
| `TaskService` | Apply business logic to tasks |
| `Console` | Display tasks and get user input |

---

## Data Models

### Task Model Specification

**Location:** `src/models/task.py`

**Purpose:** Define the structure and behavior of a single task.

**Requirements:**

```python
from dataclasses import dataclass, field
from datetime import datetime
from typing import Optional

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
    
    # Implementation details in feature spec
```

**Field Specifications:**

| Field | Type | Required | Constraints | Example |
|-------|------|----------|-------------|---------|
| `id` | `int` | Yes | Auto-incremented, unique | 1, 2, 3 |
| `title` | `str` | Yes | 1-200 chars, non-empty | "Buy groceries" |
| `description` | `str` | No | Max 1000 chars, empty string OK | "Milk, eggs, bread" |
| `completed` | `bool` | No | Default False | True/False |
| `created_at` | `datetime` | Yes | Auto-set on creation | 2025-12-01T10:30:00 |
| `updated_at` | `datetime` | Yes | Updated on any modification | 2025-12-01T14:45:00 |

**Validation Rules:**

1. **Title validation:**
   - Must not be empty after stripping whitespace
   - Must be between 1-200 characters
   - Whitespace trimmed on assignment
   - Error: "Title must be 1-200 characters"

2. **Description validation:**
   - Optional (can be None or empty string)
   - Max 1000 characters if provided
   - Whitespace trimmed on assignment
   - Error: "Description must be max 1000 characters"

3. **Completed validation:**
   - Must be boolean
   - Defaults to False
   - Can only be True or False

4. **Timestamp behavior:**
   - `created_at` set once at creation, never changes
   - `updated_at` set to current time at creation
   - `updated_at` updated every time task is modified
   - Use `datetime.now()` with UTC assumption

**Methods:**

```python
def to_dict(self) -> dict[str, Any]:
    """Convert task to dictionary for display."""
    
def update(self, title: str | None = None, 
           description: str | None = None) -> None:
    """Update task fields and refresh updated_at."""
    
def mark_complete(self) -> None:
    """Mark task as complete and update timestamp."""
    
def mark_incomplete(self) -> None:
    """Mark task as incomplete and update timestamp."""
    
def toggle_completion(self) -> None:
    """Toggle completion status and update timestamp."""
```

---

## Core Features

### Feature 1: Add Task

**Spec File:** `specs/phase1/features/add-task.md`

**Purpose:** Create a new task with a title and optional description.

**User Stories:**
- As a user, I want to quickly add a task by entering a title
- As a user, I want to optionally provide a description for context
- As a user, I want confirmation that the task was created
- As a user, I want to see the new task's ID immediately

**Acceptance Criteria:**

1. **Input Validation:**
   - Title is required and must be 1-200 characters
   - Description is optional and max 1000 characters
   - Whitespace trimmed from both
   - Non-string inputs rejected with error

2. **Task Creation:**
   - New task assigned unique, auto-incremented ID
   - Task creation timestamp recorded automatically
   - Initial state: `completed = False`
   - Task stored in repository

3. **User Feedback:**
   - Success: "✓ Task created! ID: {id}, Title: {title}"
   - Error: Clear message describing the problem
   - No silent failures

4. **Data Integrity:**
   - Each task has unique ID
   - No duplicate tasks from same input
   - IDs never reused even if task deleted

**CLI Interaction:**

```
> add
Enter task title: Buy groceries
Enter description (optional, leave blank to skip): Milk, eggs, bread
✓ Task created! ID: 1
  Title: Buy groceries
  Description: Milk, eggs, bread
  Created: 2025-12-01 10:30:00
```

**Alternative Flow (No Description):**

```
> add
Enter task title: Call mom
Enter description (optional, leave blank to skip): 
✓ Task created! ID: 2
  Title: Call mom
  Description: (none)
  Created: 2025-12-01 10:35:00
```

**Error Cases:**

```
# Empty title
> add
Enter task title: 
❌ Error: Title must be 1-200 characters and non-empty

# Title too long
> add
Enter task title: [201+ characters]
❌ Error: Title must be 1-200 characters

# Description too long
> add
Enter task title: Buy groceries
Enter description: [1001+ characters]
❌ Error: Description must be max 1000 characters
```

**Implementation Layers:**

1. **CLI Layer (console.py):**
   - Prompt user for title and description
   - Validate input is not None
   - Call `task_service.add_task(title, description)`
   - Display success/error message

2. **Service Layer (task_service.py):**
   - Validate title: 1-200 chars, non-empty
   - Validate description: 0-1000 chars
   - Call `task_repository.add_task(title, description)`
   - Return task object with ID
   - Raise `ValueError` if validation fails

3. **Repository Layer (task_repository.py):**
   - Generate next ID (auto-increment)
   - Create Task object with auto-set timestamps
   - Store in in-memory collection
   - Return stored task

4. **Model Layer (task.py):**
   - Task dataclass with all fields
   - Timestamp set to `datetime.now()`

---

### Feature 2: View Task List

**Spec File:** `specs/phase1/features/view-tasks.md`

**Purpose:** Display all tasks in a clear, organized format.

**User Stories:**
- As a user, I want to see all my tasks at a glance
- As a user, I want clear indication of which tasks are complete
- As a user, I want to see when tasks were created
- As a user, I want easy-to-scan formatting

**Acceptance Criteria:**

1. **Display Format:**
   - Table format with columns: ID, Title, Status, Created Date
   - Status shown as: `✓` (complete) or `☐` (incomplete)
   - Dates formatted as: `YYYY-MM-DD HH:MM:SS`
   - Tasks sorted by ID (creation order)
   - Clear column headers with borders

2. **Empty List:**
   - Show message: "No tasks yet! Create one with 'add'"
   - No table displayed
   - No errors

3. **Task Information:**
   - Show ID, title (truncated if >50 chars), status, created_at
   - Description shown on separate line if present
   - Don't show completed status separately (in table)

4. **Summary:**
   - Show total task count
   - Show completed task count
   - Show pending task count

**CLI Output - With Tasks:**

```
╔════╦══════════════════════╦════════╦═══════════════════════╗
║ ID ║ Title                ║ Status ║ Created               ║
╠════╬══════════════════════╬════════╬═══════════════════════╣
║ 1  ║ Buy groceries        ║ ☐      ║ 2025-12-01 10:30:00   ║
║    ║ Description: Milk... ║        ║                       ║
╠════╬══════════════════════╬════════╬═══════════════════════╣
║ 2  ║ Call mom             ║ ✓      ║ 2025-12-01 10:35:00   ║
║    ║ (no description)     ║        ║                       ║
╚════╩══════════════════════╩════════╩═══════════════════════╝

Summary: 2 total tasks, 1 completed, 1 pending
```

**CLI Output - Empty List:**

```
No tasks yet! Create one with 'add'
```

**CLI Output - One Task:**

```
╔════╦══════════════════════╦════════╦═══════════════════════╗
║ ID ║ Title                ║ Status ║ Created               ║
╠════╬══════════════════════╬════════╬═══════════════════════╣
║ 1  ║ Buy groceries        ║ ☐      ║ 2025-12-01 10:30:00   ║
║    ║ Description: Milk... ║        ║                       ║
╚════╩══════════════════════╩════════╩═══════════════════════╝

Summary: 1 total task, 0 completed, 1 pending
```

---

### Feature 3: Mark Task Complete

**Spec File:** `specs/phase1/features/mark-complete.md`

**Purpose:** Toggle a task's completion status.

**User Stories:**
- As a user, I want to mark a task as complete when done
- As a user, I want to unmark a task if I made a mistake
- As a user, I want instant confirmation of the status change
- As a user, I want to see the new status immediately

**Acceptance Criteria:**

1. **Status Toggle:**
   - If task incomplete → mark complete (✓)
   - If task complete → mark incomplete (☐)
   - `updated_at` timestamp refreshed
   - No other fields affected

2. **Task Selection:**
   - User provides task ID
   - Must be valid integer
   - Task must exist
   - Show error if not found

3. **User Feedback:**
   - Success: "✓ Task {id} marked as {status}!"
   - Show new status and title
   - Error: "❌ Task {id} not found"
   - Error: "❌ Invalid ID format"

4. **Data Integrity:**
   - Only the specified task affected
   - Timestamp updated immediately
   - No data loss

**CLI Interaction - Mark Complete:**

```
> complete
Enter task ID to toggle: 1
✓ Task 1 marked as complete!
  Title: Buy groceries
  New Status: ✓

Current task state:
  - Completed: True
  - Last updated: 2025-12-01 11:00:00
```

**CLI Interaction - Mark Incomplete:**

```
> complete
Enter task ID to toggle: 1
✓ Task 1 marked as incomplete!
  Title: Buy groceries
  New Status: ☐

Current task state:
  - Completed: False
  - Last updated: 2025-12-01 11:05:00
```

**Error Cases:**

```
# Task doesn't exist
> complete
Enter task ID to toggle: 99
❌ Error: Task 99 not found

# Invalid ID format
> complete
Enter task ID to toggle: abc
❌ Error: Task ID must be a number

# ID is negative
> complete
Enter task ID to toggle: -1
❌ Error: Task ID must be positive
```

---

### Feature 4: Update Task

**Spec File:** `specs/phase1/features/update-task.md`

**Purpose:** Modify an existing task's title and/or description.

**User Stories:**
- As a user, I want to fix the title of a task
- As a user, I want to add or change the description
- As a user, I want to keep unchanged fields as they are
- As a user, I want confirmation of what changed

**Acceptance Criteria:**

1. **Update Options:**
   - Update title only (leave description blank)
   - Update description only (leave title blank)
   - Update both title and description
   - Skip field by leaving blank (no change)

2. **Validation:**
   - Task must exist by ID
   - New title: 1-200 chars if provided
   - New description: 0-1000 chars if provided
   - Unchanged fields retain old value
   - Error if no changes provided (both blank)

3. **Timestamp Update:**
   - `updated_at` set to current time
   - `created_at` never changes
   - Completed status unchanged

4. **User Feedback:**
   - Show before and after values
   - Confirmation message with new state
   - Error message if validation fails
   - Helpful message if no changes made

**CLI Interaction - Update Title Only:**

```
> update
Enter task ID to update: 1
Current title: Buy groceries
Enter new title (leave blank to skip): Buy groceries and fruits
Enter new description (leave blank to skip): 

✓ Task 1 updated!
  Title: Buy groceries → Buy groceries and fruits
  Description: Milk, eggs, bread (unchanged)
  Last updated: 2025-12-01 11:30:00
```

**CLI Interaction - Update Description Only:**

```
> update
Enter task ID to update: 2
Current title: Call mom
Enter new title (leave blank to skip): 
Current description: (none)
Enter new description (leave blank to skip): Call before 5 PM

✓ Task 2 updated!
  Title: Call mom (unchanged)
  Description: (none) → Call before 5 PM
  Last updated: 2025-12-01 11:35:00
```

**CLI Interaction - Update Both:**

```
> update
Enter task ID to update: 3
Current title: Project work
Enter new title (leave blank to skip): Finish quarterly report
Current description: (none)
Enter new description (leave blank to skip): Send to manager by EOD

✓ Task 3 updated!
  Title: Project work → Finish quarterly report
  Description: (none) → Send to manager by EOD
  Last updated: 2025-12-01 11:40:00
```

**Error Cases:**

```
# Task not found
> update
Enter task ID to update: 99
❌ Error: Task 99 not found

# Both fields blank (no change)
> update
Enter task ID to update: 1
Current title: Buy groceries
Enter new title (leave blank to skip): 
Current description: Milk, eggs, bread
Enter new description (leave blank to skip): 
❌ Error: No changes provided. Update at least one field.

# New title too long
> update
Enter task ID to update: 1
Enter new title: [201+ characters]
❌ Error: New title must be 1-200 characters
```

---

### Feature 5: Delete Task

**Spec File:** `specs/phase1/features/delete-task.md`

**Purpose:** Permanently remove a task from the list.

**User Stories:**
- As a user, I want to delete tasks I no longer need
- As a user, I want confirmation before permanently deleting
- As a user, I want clear feedback that deletion succeeded
- As a user, I want to prevent accidental deletions

**Acceptance Criteria:**

1. **Task Selection:**
   - User provides task ID
   - Task must exist
   - ID must be valid integer
   - Error if task not found

2. **Confirmation:**
   - Ask user: "Are you sure? (yes/no)"
   - Require explicit "yes" to proceed
   - "no", empty input, or invalid input = cancel
   - Case-insensitive ("YES", "Yes", "yes" all OK)

3. **Deletion:**
   - Task permanently removed from storage
   - IDs of other tasks unchanged
   - Deleted task ID never reused

4. **User Feedback:**
   - Success: "✓ Task {id} deleted: {title}"
   - Cancelled: "✗ Deletion cancelled"
   - Error: "❌ Task {id} not found"

5. **Data Integrity:**
   - Only specified task deleted
   - Other tasks unaffected
   - No orphaned data

**CLI Interaction - Successful Deletion:**

```
> delete
Enter task ID to delete: 2
Task to delete:
  ID: 2
  Title: Call mom
  Status: Complete
  
Are you sure? (yes/no): yes
✓ Task 2 deleted!

Remaining tasks: 2 total
```

**CLI Interaction - Cancelled Deletion:**

```
> delete
Enter task ID to delete: 1
Task to delete:
  ID: 1
  Title: Buy groceries
  Status: Incomplete
  
Are you sure? (yes/no): no
✗ Deletion cancelled

Task 1 remains in your list.
```

**Error Cases:**

```
# Task not found
> delete
Enter task ID to delete: 99
❌ Error: Task 99 not found

# Invalid ID format
> delete
Enter task ID to delete: abc
❌ Error: Task ID must be a number

# Cancelled with empty input
> delete
Enter task ID to delete: 1
Task to delete:
  ID: 1
  Title: Buy groceries
  
Are you sure? (yes/no): 
✗ Deletion cancelled
```

---

## CLI Interface

### Main Menu System

**Location:** `src/cli/console.py`

**Purpose:** Provide user-friendly command-line interface.

**Main Menu Flow:**

```
┌─────────────────────────────────────────────┐
│   Welcome to Todo Manager - Phase 1         │
│   Type a command or 'help' for options      │
└─────────────────────────────────────────────┘
                      │
        ┌─────────────┼─────────────┐
        │             │             │
        ▼             ▼             ▼
    [Valid]      [Invalid]    [Help/Exit]
        │             │             │
   Execute         Show         Display
   Command         Error        Options
        │             │             │
        └─────────────┼─────────────┘
                      │
              Return to Menu
```

**Commands:**

| Command | Alias | Action |
|---------|-------|--------|
| `add` | `a` | Create new task |
| `list` | `l` | Show all tasks |
| `complete` | `c` | Toggle task completion |
| `update` | `u` | Modify task |
| `delete` | `d` | Remove task |
| `help` | `h` | Show commands |
| `quit` / `exit` | `q` / `x` | Exit program |

**Main Loop:**

```python
while True:
    display_menu_prompt()      # ">"
    command = get_user_input() # Read input
    command = command.lower().strip()
    
    if command in ['quit', 'exit', 'q', 'x']:
        display_goodbye_message()
        break
    elif command in ['help', 'h']:
        display_help()
    elif command in ['add', 'a']:
        handle_add_task()
    elif command in ['list', 'l']:
        handle_list_tasks()
    elif command in ['complete', 'c']:
        handle_mark_complete()
    elif command in ['update', 'u']:
        handle_update_task()
    elif command in ['delete', 'd']:
        handle_delete_task()
    else:
        display_unknown_command_error(command)
```

### User Experience Details

**Prompt Formatting:**

```
> ← User types here
  
Enter task title: ← With context
✓ Success message
❌ Error message
⚠ Warning message
```

**Help Screen:**

```
╔═══════════════════════════════════════════════════════╗
║         Todo Manager - Available Commands             ║
╠═══════════════════════════════════════════════════════╣
║ add, a          - Create a new task                   ║
║ list, l         - Show all tasks                      ║
║ complete, c     - Mark task complete/incomplete       ║
║ update, u       - Modify task title or description    ║
║ delete, d       - Remove a task                       ║
║ help, h         - Show this help message              ║
║ quit, exit, q, x - Exit the program                   ║
╠═══════════════════════════════════════════════════════╣
║ Example: Type 'add' and press Enter to start          ║
╚═══════════════════════════════════════════════════════╝
```

**Welcome Message:**

```
╔═══════════════════════════════════════════════════════╗
║                                                       ║
║        Welcome to Todo Manager - Phase 1              ║
║     Spec-Driven Development with Claude Code          ║
║                                                       ║
║  Type 'help' to see available commands                ║
║  Type 'quit' to exit                                  ║
║                                                       ║
╚═══════════════════════════════════════════════════════╝
```

**Goodbye Message:**

```
╔═══════════════════════════════════════════════════════╗
║                                                       ║
║           Thank you for using Todo Manager            ║
║                                                       ║
║  Your tasks have been saved in this session           ║
║              Goodbye! 👋                              ║
║                                                       ║
╚═══════════════════════════════════════════════════════╝
```

---

## Testing Strategy

### Test Coverage Goals

- **Unit Tests:** >80% code coverage
- **Services Layer:** All business logic tested
- **Repository Layer:** All CRUD operations tested
- **Models:** Validation and edge cases tested
- **CLI Layer:** Command parsing and routing tested (selective)

### Test File Organization

**Location:** `tests/`

```
tests/
├── __init__.py
├── test_models.py           # Task model tests
├── test_repository.py       # TaskRepository tests
├── test_services.py         # TaskService tests
└── test_cli.py              # Console interface tests
```

### Unit Tests: Model Layer

**File:** `tests/test_models.py`

```python
import pytest
from datetime import datetime
from src.models.task import Task

class TestTaskModel:
    
    def test_task_creation_with_required_fields(self):
        """Task created with only required fields."""
        # Task with title only
        # Expected: description=None, completed=False, timestamps set
        
    def test_task_creation_with_all_fields(self):
        """Task created with title and description."""
        # Task with both fields
        # Expected: all fields set correctly
        
    def test_title_validation_empty(self):
        """Empty title raises ValueError."""
        # Should reject empty strings and whitespace-only
        
    def test_title_validation_too_long(self):
        """Title >200 chars raises ValueError."""
        
    def test_title_whitespace_trimmed(self):
        """Whitespace trimmed from title."""
        # "  Buy groceries  " → "Buy groceries"
        
    def test_description_validation_too_long(self):
        """Description >1000 chars raises ValueError."""
        
    def test_task_toggle_completion(self):
        """Toggle completion status."""
        # incomplete → complete → incomplete
        
    def test_task_mark_complete(self):
        """Mark task complete."""
        # completed = False → True
        
    def test_task_mark_incomplete(self):
        """Mark task incomplete."""
        # completed = True → False
        
    def test_updated_at_refreshed_on_mark_complete(self):
        """updated_at timestamp updated when completing."""
        
    def test_task_update_title_only(self):
        """Update only title field."""
        
    def test_task_update_description_only(self):
        """Update only description field."""
        
    def test_task_created_at_never_changes(self):
        """created_at immutable."""
```

### Unit Tests: Repository Layer

**File:** `tests/test_repository.py`

```python
import pytest
from src.repository.task_repository import TaskRepository
from src.models.task import Task

class TestTaskRepository:
    
    @pytest.fixture
    def repo(self):
        """Fresh repository for each test."""
        return TaskRepository()
    
    def test_add_task_single(self, repo):
        """Add single task to repository."""
        # add_task("Buy milk") → task with id=1
        
    def test_add_task_multiple(self, repo):
        """Add multiple tasks."""
        # tasks get sequential IDs: 1, 2, 3
        
    def test_add_task_returns_task_with_id(self, repo):
        """Added task has assigned ID."""
        
    def test_get_task_by_id(self, repo):
        """Retrieve task by ID."""
        
    def test_get_task_not_found(self, repo):
        """Retrieving non-existent task returns None."""
        
    def test_get_all_tasks_empty(self, repo):
        """Empty repository returns empty list."""
        
    def test_get_all_tasks_multiple(self, repo):
        """Get all tasks returns in creation order."""
        
    def test_update_task_title(self, repo):
        """Update task title."""
        
    def test_update_task_description(self, repo):
        """Update task description."""
        
    def test_update_task_not_found(self, repo):
        """Updating non-existent task raises error."""
        
    def test_delete_task(self, repo):
        """Delete task removes from repository."""
        
    def test_delete_task_not_found(self, repo):
        """Deleting non-existent task raises error."""
        
    def test_task_id_auto_increment(self, repo):
        """Task IDs never reused even after deletion."""
        # Add task 1, delete it, add new task → ID is 2, not 1
        
    def test_repository_isolation(self):
        """Multiple repositories are independent."""
        # repo1 tasks don't affect repo2
```

### Unit Tests: Service Layer

**File:** `tests/test_services.py`

```python
import pytest
from src.services.task_service import TaskService
from src.repository.task_repository import TaskRepository

class TestTaskService:
    
    @pytest.fixture
    def service(self):
        """Fresh service for each test."""
        repo = TaskRepository()
        return TaskService(repo)
    
    def test_add_task_valid(self, service):
        """Add valid task."""
        # Should create and return task
        
    def test_add_task_invalid_title_empty(self, service):
        """Add task with empty title raises ValueError."""
        
    def test_add_task_invalid_title_long(self, service):
        """Add task with >200 char title raises ValueError."""
        
    def test_add_task_invalid_description_long(self, service):
        """Add task with >1000 char description raises ValueError."""
        
    def test_add_task_trims_whitespace(self, service):
        """Whitespace trimmed from input."""
        
    def test_list_tasks_empty(self, service):
        """List tasks when none exist returns empty list."""
        
    def test_list_tasks_multiple(self, service):
        """List tasks returns all tasks in order."""
        
    def test_get_task_by_id_found(self, service):
        """Get task by valid ID returns task."""
        
    def test_get_task_by_id_not_found(self, service):
        """Get task by invalid ID raises error."""
        
    def test_mark_task_complete(self, service):
        """Mark task complete succeeds."""
        
    def test_mark_task_complete_not_found(self, service):
        """Mark non-existent task raises error."""
        
    def test_update_task_title(self, service):
        """Update task title succeeds."""
        
    def test_update_task_no_changes(self, service):
        """Update with no changes raises error."""
        
    def test_update_task_invalid(self, service):
        """Update with invalid data raises error."""
        
    def test_delete_task(self, service):
        """Delete task succeeds."""
        
    def test_delete_task_not_found(self, service):
        """Delete non-existent task raises error."""
```

### Running Tests

```bash
# Run all tests
pytest

# Run with coverage report
pytest --cov=src --cov-report=html

# Run specific test file
pytest tests/test_models.py

# Run specific test
pytest tests/test_models.py::TestTaskModel::test_task_creation_with_required_fields

# Run with verbose output
pytest -v

# Run and stop on first failure
pytest -x

# Show print statements
pytest -s
```

---

## Deliverables

### Final Submission Checklist

- [ ] **Repository**
  - [ ] Public GitHub repository created
  - [ ] All code committed with clear messages
  - [ ] `.gitignore` configured for Python
  - [ ] README.md with setup instructions

- [ ] **Code**
  - [ ] `src/models/task.py` - Task dataclass
  - [ ] `src/repository/task_repository.py` - In-memory storage
  - [ ] `src/services/task_service.py` - Business logic
  - [ ] `src/cli/console.py` - CLI interface
  - [ ] `src/main.py` - Entry point
  - [ ] All with full type hints

- [ ] **Specifications**
  - [ ] `specs/constitution.md` - Full project constitution
  - [ ] `specs/phase1/overview.md` - Phase 1 overview
  - [ ] `specs/phase1/architecture.md` - Architecture details
  - [ ] `specs/phase1/features/task-model.md` - Task model spec
  - [ ] `specs/phase1/features/add-task.md` - Add feature spec
  - [ ] `specs/phase1/features/delete-task.md` - Delete spec
  - [ ] `specs/phase1/features/update-task.md` - Update spec
  - [ ] `specs/phase1/features/view-tasks.md` - View spec
  - [ ] `specs/phase1/features/mark-complete.md` - Complete spec

- [ ] **Documentation**
  - [ ] `CLAUDE.md` - Claude Code instructions
  - [ ] `README.md` - Setup and usage guide
  - [ ] Docstrings in all functions
  - [ ] Type hints on all functions

- [ ] **Configuration**
  - [ ] `pyproject.toml` - Dependencies configured
  - [ ] `uv.lock` - Locked dependencies
  - [ ] `pytest.ini` - Test configuration
  - [ ] `.spec-kit/config.yaml` - Spec-Kit config

- [ ] **Tests**
  - [ ] `tests/test_models.py` - Model tests (>80% coverage)
  - [ ] `tests/test_repository.py` - Repository tests
  - [ ] `tests/test_services.py` - Service tests
  - [ ] `tests/test_cli.py` - CLI tests (basic)
  - [ ] All tests passing
  - [ ] Coverage report generated

- [ ] **Execution**
  - [ ] Application runs without errors
  - [ ] All 5 features work correctly
  - [ ] CLI prompts are clear and helpful
  - [ ] Error messages are descriptive
  - [ ] No data loss or corruption

- [ ] **Demo Video**
  - [ ] Created (<90 seconds)
  - [ ] Shows all 5 features
  - [ ] Demonstrates spec-driven workflow
  - [ ] Audio clear and narrated
  - [ ] Uploaded to accessible link

### Demo Video Script (90 seconds max)

```
[0-5s] Welcome
"This is Phase 1 of Evolution of Todo - an in-memory Python console app
built using spec-driven development."

[5-20s] Add Task
"First, I'll add a task. Type 'add', provide a title and description..."
[Show adding "Buy groceries" with description]

[20-30s] View Tasks
"View all tasks with the 'list' command."
[Show table of tasks with status indicators]

[30-45s] Update & Complete
"I can update tasks and mark them complete..."
[Show update task, then mark complete]

[45-60s] Delete Task
"I can delete tasks with confirmation..."
[Show delete with confirmation]

[60-85s] Code Quality
"All code is built on spec-driven development. Here's our architecture..."
[Show GitHub repo structure, key files]

[85-90s] Closing
"Phase 1 complete with clean architecture, full type safety, and >80% 
test coverage. Thanks!"
```

### CLAUDE.md Template

**Location:** `CLAUDE.md`

```markdown
# Phase I: Todo Console App - Claude Code Instructions

## Project Overview

This is Phase 1 of Evolution of Todo - an in-memory Python console app
built with spec-driven development methodology.

## How to Work on This Project

### 1. Always Start with Specs

Before implementing ANY feature, read the corresponding specification:

- @specs/phase1/features/add-task.md
- @specs/phase1/features/delete-task.md
- @specs/phase1/features/update-task.md
- @specs/phase1/features/view-tasks.md
- @specs/phase1/features/mark-complete.md

### 2. Follow the Architecture

Code is organized in 4 layers. Each layer has ONE responsibility:

- **Layer 1: CLI** (`src/cli/console.py`)
  - Handle user input/output
  - Call TaskService methods
  - Display formatted output

- **Layer 2: Service** (`src/services/task_service.py`)
  - Validate input data
  - Apply business logic
  - Call TaskRepository methods
  - Raise errors for invalid input

- **Layer 3: Model** (`src/models/task.py`)
  - Define Task dataclass
  - Validate fields
  - Provide methods for task operations

- **Layer 4: Repository** (`src/repository/task_repository.py`)
  - Store tasks in memory (Python list/dict)
  - Provide CRUD operations
  - Maintain auto-incrementing IDs

### 3. Implementation Process

1. **Read the spec** for the feature you're building
2. **Implement in order**: Model → Repository → Service → CLI
3. **Use type hints everywhere** - Python 3.13+ strict typing
4. **Test as you go** - Unit tests for each layer
5. **Don't write code manually** - Refine the spec until Claude Code gets it right

### 4. Code Patterns

**Dependency Injection:**
```python
class TaskService:
    def __init__(self, repository: TaskRepository):
        self.repository = repository  # Injected, not created
```

**Error Handling:**
```python
def add_task(self, title: str, description: str | None = None) -> Task:
    if not title or len(title.strip()) == 0:
        raise ValueError("Title must be 1-200 characters")
    # ... implementation
```

**Type Hints:**
```python
def list_tasks(self) -> list[Task]:
    return self.repository.get_all()

def mark_complete(self, task_id: int) -> Task:
    # ...
```

### 5. Key Files to Know

- `pyproject.toml` - Project config and dependencies
- `src/main.py` - Entry point, initializes app
- `tests/` - All test files
- `specs/phase1/` - All specifications
- `CLAUDE.md` - This file

### 6. Running the App

```bash
# Install dependencies
uv pip install -e ".[dev]"

# Run the app
python src/main.py

# Run tests
pytest

# Type checking
mypy src/
```

### 7. When Refining Specs

If Claude Code can't figure out how to implement something:

1. **Be more specific** - Add examples and edge cases
2. **Break it down** - Split into smaller specs
3. **Show expected behavior** - Use CLI examples
4. **Clarify requirements** - Remove ambiguity

Remember: Specs are the contract. If spec is unclear, implementation will be wrong.

## Testing

Run tests after each feature:

```bash
pytest --cov=src
```

Aim for >80% coverage on src/ directory.

## Success Criteria

✅ All 5 features working correctly
✅ CLI is user-friendly and clear
✅ No manual code writing - all from specs
✅ Type hints throughout
✅ >80% test coverage
✅ Clean git history with spec-first commits
```

### README.md Template

```markdown
# Phase I: Todo In-Memory Console App

Spec-driven development example - building a command-line task manager 
in Python with clean architecture and >80% test coverage.

## Features

- ✅ Add tasks with title and description
- ✅ View all tasks in formatted table
- ✅ Mark tasks complete/incomplete
- ✅ Update task details
- ✅ Delete tasks with confirmation

## Quick Start

### Requirements
- Python 3.13+
- UV package manager

### Installation

```bash
# Clone repository
git clone https://github.com/YOUR-USERNAME/todo-phase1.git
cd todo-phase1

# Install UV
curl -LsSf https://astral.sh/uv/install.sh | sh

# Create virtual environment
uv venv
source .venv/bin/activate

# Install project and dependencies
uv pip install -e ".[dev]"
```

### Running the App

```bash
python src/main.py
```

### Example Usage

```
> add
Enter task title: Buy groceries
Enter description (optional): Milk, eggs, bread
✓ Task created! ID: 1

> list
[Shows table of all tasks]

> complete
Enter task ID to toggle: 1
✓ Task 1 marked as complete!

> help
[Shows all available commands]

> quit
[Exits application]
```

## Development

### Run Tests

```bash
pytest                           # Run all tests
pytest --cov=src                # With coverage
pytest -v                       # Verbose output
```

### Type Checking

```bash
mypy src/
```

### Code Formatting

```bash
black src/ tests/
```

## Architecture

The project follows a 4-layer architecture:

```
CLI Layer (console.py)
    ↓
Service Layer (task_service.py)
    ↓
Model Layer (task.py)
    ↓
Repository Layer (task_repository.py)
```

See `specs/phase1/architecture.md` for details.

## Specifications

All development driven by specifications:

- `specs/phase1/overview.md` - Phase overview
- `specs/phase1/architecture.md` - Architecture details
- `specs/phase1/features/` - Feature specifications

## Test Coverage

Current coverage: **>80%**

```
src/models/task.py           92%
src/repository/task_repository.py  88%
src/services/task_service.py 85%
src/cli/console.py           71%
```

## Contributing

This project uses spec-driven development:

1. Read the relevant spec in `specs/phase1/features/`
2. Implement using Claude Code
3. Refine spec if needed
4. All tests must pass

See `CLAUDE.md` for detailed workflow.

## License

MIT

## Author

Built for Hackathon II: Spec-Driven Development
```

---

## Summary

This Phase I specification provides everything needed to build a production-quality console application:

✅ **Clear architecture** - 4-layer design  
✅ **Detailed features** - 5 core use cases  
✅ **Complete testing strategy** - >80% coverage  
✅ **User experience** - Clear CLI interface  
✅ **Type safety** - Full Python type hints  
✅ **Developer experience** - Clear CLAUDE.md instructions  

Use this specification as your source of truth. Pass it to Claude Code and refine iteratively until implementation matches the spec perfectly.