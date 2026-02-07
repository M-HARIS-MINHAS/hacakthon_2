# CLI Command Contracts: Phase I

**Feature**: Phase I – Detailed Specifications: In-Memory Todo Console App  
**Date**: 2025-12-05  
**Status**: Complete

## Overview

This document defines the CLI command interface contracts for Phase I. Since this is a command-line application (not a REST API), contracts specify command syntax, input/output formats, and expected behaviors.

## Command Interface Contract

### Command Format

All commands follow this pattern:
```
> [command] [arguments]
```

Where:
- `>` is the prompt symbol
- `[command]` is a command name or alias
- `[arguments]` are optional command-specific inputs

### Command List

| Command | Aliases | Description | Interactive |
|---------|---------|-------------|-------------|
| `add` | `a` | Create new task | Yes (prompts for input) |
| `list` | `l` | Display all tasks | No |
| `complete` | `c` | Toggle task completion | Yes (prompts for ID) |
| `update` | `u` | Modify task | Yes (prompts for ID and fields) |
| `delete` | `d` | Remove task | Yes (prompts for ID and confirmation) |
| `help` | `h` | Show help message | No |
| `quit` | `exit`, `q`, `x` | Exit application | No |

## Command Contracts

### Contract: ADD_TASK

**Command**: `add` or `a`

**Input Flow**:
1. User enters `add` or `a`
2. System prompts: `Enter task title: `
3. User enters title (required)
4. System prompts: `Enter description (optional, leave blank to skip): `
5. User enters description (optional)

**Input Validation**:
- Title: Required, 1-200 characters, non-empty after trim
- Description: Optional, max 1000 characters if provided

**Output (Success)**:
```
✓ Task created! ID: {id}
  Title: {title}
  Description: {description or "(none)"}
  Created: {created_at formatted as YYYY-MM-DD HH:MM:SS}
```

**Output (Error)**:
```
❌ Error: {error_message}
```

**Error Cases**:
- Empty title: "Title must be 1-200 characters and non-empty"
- Title too long: "Title must be 1-200 characters"
- Description too long: "Description must be max 1000 characters"

**Side Effects**:
- New task created in repository
- Task assigned unique auto-incremented ID
- Timestamps set automatically

---

### Contract: LIST_TASKS

**Command**: `list` or `l`

**Input Flow**:
1. User enters `list` or `l`
2. System displays task table immediately

**Input Validation**: None (no user input)

**Output (With Tasks)**:
```
╔════╦══════════════════════╦════════╦═══════════════════════╗
║ ID ║ Title                ║ Status ║ Created               ║
╠════╬══════════════════════╬════════╬═══════════════════════╣
║ {id} ║ {title (truncated)} ║ {✓ or ☐} ║ {created_at} ║
║    ║ Description: {desc}  ║        ║                       ║
╠════╬══════════════════════╬════════╬═══════════════════════╣
...
╚════╩══════════════════════╩════════╩═══════════════════════╝

Summary: {total} total tasks, {completed} completed, {pending} pending
```

**Output (Empty List)**:
```
No tasks yet! Create one with 'add'
```

**Formatting Rules**:
- Title truncated to 50 characters if longer (with ellipsis)
- Status: `✓` for complete, `☐` for incomplete
- Date format: `YYYY-MM-DD HH:MM:SS`
- Tasks sorted by ID (creation order)
- Description shown on separate line if present

**Side Effects**: None (read-only operation)

---

### Contract: COMPLETE_TASK

**Command**: `complete` or `c`

**Input Flow**:
1. User enters `complete` or `c`
2. System prompts: `Enter task ID to toggle: `
3. User enters task ID (integer)

**Input Validation**:
- ID must be valid integer
- ID must be positive
- Task must exist

**Output (Success - Marked Complete)**:
```
✓ Task {id} marked as complete!
  Title: {title}
  New Status: ✓

Current task state:
  - Completed: True
  - Last updated: {updated_at formatted as YYYY-MM-DD HH:MM:SS}
```

**Output (Success - Marked Incomplete)**:
```
✓ Task {id} marked as incomplete!
  Title: {title}
  New Status: ☐

Current task state:
  - Completed: False
  - Last updated: {updated_at formatted as YYYY-MM-DD HH:MM:SS}
```

**Output (Error)**:
```
❌ Error: {error_message}
```

**Error Cases**:
- Task not found: "Task {id} not found"
- Invalid ID format: "Task ID must be a number"
- Negative ID: "Task ID must be positive"

**Side Effects**:
- Task completion status toggled
- `updated_at` timestamp refreshed
- No other fields modified

---

### Contract: UPDATE_TASK

**Command**: `update` or `u`

**Input Flow**:
1. User enters `update` or `u`
2. System prompts: `Enter task ID to update: `
3. User enters task ID
4. System displays: `Current title: {title}`
5. System prompts: `Enter new title (leave blank to skip): `
6. User enters new title or blank
7. System displays: `Current description: {description or "(none)"}`
8. System prompts: `Enter new description (leave blank to skip): `
9. User enters new description or blank

**Input Validation**:
- Task must exist
- At least one field (title or description) must be provided
- New title: 1-200 characters if provided
- New description: 0-1000 characters if provided

**Output (Success)**:
```
✓ Task {id} updated!
  Title: {old_title} → {new_title} (or "unchanged")
  Description: {old_desc} → {new_desc} (or "unchanged")
  Last updated: {updated_at formatted as YYYY-MM-DD HH:MM:SS}
```

**Output (Error)**:
```
❌ Error: {error_message}
```

**Error Cases**:
- Task not found: "Task {id} not found"
- No changes: "No changes provided. Update at least one field."
- Invalid title: "New title must be 1-200 characters"
- Invalid description: "New description must be max 1000 characters"

**Side Effects**:
- Task fields updated (only provided fields)
- `updated_at` timestamp refreshed
- `created_at` unchanged
- Completion status unchanged

---

### Contract: DELETE_TASK

**Command**: `delete` or `d`

**Input Flow**:
1. User enters `delete` or `d`
2. System prompts: `Enter task ID to delete: `
3. User enters task ID
4. System displays task details:
   ```
   Task to delete:
     ID: {id}
     Title: {title}
     Status: {Complete/Incomplete}
   ```
5. System prompts: `Are you sure? (yes/no): `
6. User enters confirmation

**Input Validation**:
- Task must exist
- ID must be valid integer
- Confirmation must be "yes" (case-insensitive) to proceed

**Output (Success)**:
```
✓ Task {id} deleted!

Remaining tasks: {count} total
```

**Output (Cancelled)**:
```
✗ Deletion cancelled

Task {id} remains in your list.
```

**Output (Error)**:
```
❌ Error: {error_message}
```

**Error Cases**:
- Task not found: "Task {id} not found"
- Invalid ID: "Task ID must be a number"
- Confirmation not "yes": Treated as cancellation (not error)

**Side Effects**:
- Task permanently removed from repository
- Task ID never reused
- Other tasks unaffected

---

### Contract: HELP

**Command**: `help` or `h`

**Input Flow**:
1. User enters `help` or `h`
2. System displays help message immediately

**Input Validation**: None

**Output**:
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

**Side Effects**: None

---

### Contract: QUIT

**Command**: `quit`, `exit`, `q`, or `x`

**Input Flow**:
1. User enters any quit command
2. System displays goodbye message
3. Application exits

**Input Validation**: None

**Output**:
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

**Side Effects**:
- Application terminates
- All in-memory data lost (session-only)

---

## Error Handling Contract

### Error Message Format

All errors follow this format:
```
❌ Error: {descriptive_message}
```

### Error Categories

1. **Validation Errors**: Input doesn't meet requirements
   - Example: "Title must be 1-200 characters and non-empty"

2. **Not Found Errors**: Resource doesn't exist
   - Example: "Task {id} not found"

3. **Format Errors**: Invalid input format
   - Example: "Task ID must be a number"

4. **Business Logic Errors**: Operation not allowed
   - Example: "No changes provided. Update at least one field."

### Error Handling Principles

- All errors must be user-friendly and descriptive
- No technical stack traces shown to user
- Errors don't crash the application
- User can retry after error
- Clear guidance on how to fix the error

## Input/Output Formatting

### Date/Time Format

All timestamps displayed as:
```
YYYY-MM-DD HH:MM:SS
```

Example: `2025-12-01 10:30:00`

### Status Indicators

- Complete: `✓`
- Incomplete: `☐`

### Success Indicators

- Success: `✓`
- Cancelled: `✗`
- Error: `❌`
- Warning: `⚠` (if needed)

## Command Aliases

All commands support aliases for faster input:

| Primary | Aliases |
|---------|---------|
| `add` | `a` |
| `list` | `l` |
| `complete` | `c` |
| `update` | `u` |
| `delete` | `d` |
| `help` | `h` |
| `quit` | `exit`, `q`, `x` |

Aliases are case-insensitive and work identically to primary commands.

## Interactive vs Non-Interactive Commands

### Interactive Commands
Require additional user input after command:
- `add` - Prompts for title and description
- `complete` - Prompts for task ID
- `update` - Prompts for task ID and fields
- `delete` - Prompts for task ID and confirmation

### Non-Interactive Commands
Execute immediately:
- `list` - Shows all tasks
- `help` - Shows help
- `quit` - Exits application

## Contract Compliance

All CLI implementations must:
1. Support all specified commands and aliases
2. Follow exact input/output formats
3. Handle all error cases gracefully
4. Provide user-friendly error messages
5. Maintain consistent formatting
6. Support case-insensitive commands
7. Trim whitespace from user input
8. Validate all inputs before processing

