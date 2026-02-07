# Quick Start Guide: Phase I – Detailed Specifications

**Feature**: Phase I – Detailed Specifications: In-Memory Todo Console App  
**Date**: 2025-12-05

## Overview

This quick start guide provides step-by-step instructions to set up, run, and use the Phase I Todo Console App.

## Prerequisites

- **Python**: 3.13 or higher
- **UV**: Package manager (installation instructions below)
- **Operating System**: Windows, Linux, or macOS

## Installation

### Step 1: Install UV

**Windows (PowerShell)**:
```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

**Linux/macOS**:
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

**Verify Installation**:
```bash
uv --version
```

### Step 2: Clone Repository

```bash
git clone <repository-url>
cd todo-phase1
```

### Step 3: Create Virtual Environment

```bash
uv venv
```

### Step 4: Activate Virtual Environment

**Windows (PowerShell)**:
```powershell
.venv\Scripts\activate
```

**Windows (CMD)**:
```cmd
.venv\Scripts\activate.bat
```

**Linux/macOS**:
```bash
source .venv/bin/activate
```

### Step 5: Install Dependencies

```bash
uv pip install -e ".[dev]"
```

This installs:
- Project package (editable mode)
- Development dependencies (pytest, mypy, black, ruff)

## Running the Application

### Start the App

```bash
python src/main.py
```

You should see:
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

>
```

## Basic Usage

### Add a Task

```
> add
Enter task title: Buy groceries
Enter description (optional, leave blank to skip): Milk, eggs, bread
✓ Task created! ID: 1
  Title: Buy groceries
  Description: Milk, eggs, bread
  Created: 2025-12-05 21:00:00
```

### View All Tasks

```
> list
╔════╦══════════════════════╦════════╦═══════════════════════╗
║ ID ║ Title                ║ Status ║ Created               ║
╠════╬══════════════════════╬════════╬═══════════════════════╣
║ 1  ║ Buy groceries        ║ ☐      ║ 2025-12-05 21:00:00   ║
║    ║ Description: Milk... ║        ║                       ║
╚════╩══════════════════════╩════════╩═══════════════════════╝

Summary: 1 total task, 0 completed, 1 pending
```

### Mark Task Complete

```
> complete
Enter task ID to toggle: 1
✓ Task 1 marked as complete!
  Title: Buy groceries
  New Status: ✓

Current task state:
  - Completed: True
  - Last updated: 2025-12-05 21:05:00
```

### Update a Task

```
> update
Enter task ID to update: 1
Current title: Buy groceries
Enter new title (leave blank to skip): Buy groceries and fruits
Current description: Milk, eggs, bread
Enter new description (leave blank to skip): 

✓ Task 1 updated!
  Title: Buy groceries → Buy groceries and fruits
  Description: Milk, eggs, bread (unchanged)
  Last updated: 2025-12-05 21:10:00
```

### Delete a Task

```
> delete
Enter task ID to delete: 1
Task to delete:
  ID: 1
  Title: Buy groceries and fruits
  Status: Complete

Are you sure? (yes/no): yes
✓ Task 1 deleted!

Remaining tasks: 0 total
```

### Get Help

```
> help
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
╚═══════════════════════════════════════════════════════╝
```

### Exit Application

```
> quit
╔═══════════════════════════════════════════════════════╗
║                                                       ║
║           Thank you for using Todo Manager            ║
║                                                       ║
║  Your tasks have been saved in this session           ║
║              Goodbye! 👋                              ║
║                                                       ║
╚═══════════════════════════════════════════════════════╝
```

## Command Aliases

All commands support shorter aliases:

- `a` instead of `add`
- `l` instead of `list`
- `c` instead of `complete`
- `u` instead of `update`
- `d` instead of `delete`
- `h` instead of `help`
- `q` or `x` instead of `quit`

## Development Commands

### Run Tests

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=src --cov-report=html

# Run specific test file
pytest tests/test_models.py

# Run with verbose output
pytest -v
```

### Type Checking

```bash
mypy src/
```

### Code Formatting

```bash
# Format code
black src/ tests/

# Lint code
ruff check src/ tests/
```

## Troubleshooting

### Issue: `uv: command not found`

**Solution**: Ensure UV is installed and in your PATH. Restart terminal after installation.

### Issue: `Python 3.13 not found`

**Solution**: Install Python 3.13+ from [python.org](https://www.python.org/downloads/) or use a version manager like `pyenv`.

### Issue: `ModuleNotFoundError`

**Solution**: Ensure virtual environment is activated and dependencies are installed:
```bash
uv pip install -e ".[dev]"
```

### Issue: Tests failing

**Solution**: 
1. Ensure all dependencies installed: `uv pip install -e ".[dev]"`
2. Check Python version: `python --version` (should be 3.13+)
3. Run tests with verbose output: `pytest -v`

## Project Structure

```
todo-phase1/
├── src/
│   ├── main.py              # Entry point
│   ├── models/
│   │   └── task.py          # Task dataclass
│   ├── repository/
│   │   └── task_repository.py  # In-memory storage
│   ├── services/
│   │   └── task_service.py  # Business logic
│   └── cli/
│       └── console.py       # CLI interface
├── tests/                   # Test files
├── specs/                   # Specifications
├── pyproject.toml          # Project config
└── README.md              # Full documentation
```

## Next Steps

1. **Read Specifications**: Review `specs/phase1/features/` for detailed feature specs
2. **Explore Code**: Check `src/` directory for implementation
3. **Run Tests**: Execute `pytest` to see test coverage
4. **Modify Code**: Make changes and test them
5. **Check Type Safety**: Run `mypy src/` to verify types

## Getting Help

- **Specifications**: See `specs/002-phase1-detailed-specs/spec.md`
- **Architecture**: See `specs/002-phase1-detailed-specs/plan.md`
- **Data Model**: See `specs/002-phase1-detailed-specs/data-model.md`
- **CLI Contracts**: See `specs/002-phase1-detailed-specs/contracts/cli-commands.md`

## Important Notes

- **Data Persistence**: Tasks are stored in-memory only. All data is lost when the application exits.
- **Session-Only**: This is intentional for Phase I. Persistent storage will be added in Phase II.
- **Single User**: Phase I supports only one user session. Multi-user support comes in Phase II.

## Success Criteria

You've successfully set up Phase I when:
- ✅ Application starts without errors
- ✅ You can add, list, update, complete, and delete tasks
- ✅ All tests pass: `pytest`
- ✅ Type checking passes: `mypy src/`
- ✅ Code coverage >80%: `pytest --cov=src`

Happy coding! 🚀

