# Data Model: Phase I – Detailed Specifications

**Feature**: Phase I – Detailed Specifications: In-Memory Todo Console App  
**Date**: 2025-12-05  
**Status**: Complete

## Overview

This document defines the data model for Phase I of the Evolution of Todo project. The model is intentionally simple, focusing on core task management functionality with in-memory storage.

## Core Entity: Task

### Entity Definition

**Name**: `Task`  
**Purpose**: Represents a single actionable task item in the todo list  
**Storage**: In-memory (Python list/dict in TaskRepository)

### Fields

| Field | Type | Required | Constraints | Default | Description |
|-------|------|----------|-------------|---------|-------------|
| `id` | `int` | Yes | Auto-incremented, unique, positive | N/A | Unique identifier for the task |
| `title` | `str` | Yes | 1-200 characters, non-empty after trim | N/A | Task title/name |
| `description` | `str \| None` | No | Max 1000 characters if provided | `None` | Optional task description |
| `completed` | `bool` | No | Must be boolean | `False` | Completion status |
| `created_at` | `datetime` | Yes | Auto-set on creation, immutable | `datetime.now()` | Creation timestamp |
| `updated_at` | `datetime` | Yes | Auto-set on creation, updated on modification | `datetime.now()` | Last modification timestamp |

### Field Specifications

#### ID Field
- **Type**: `int`
- **Generation**: Auto-incremented by TaskRepository
- **Uniqueness**: Guaranteed by repository implementation
- **Reusability**: IDs never reused, even after task deletion
- **Range**: Positive integers starting from 1

#### Title Field
- **Type**: `str`
- **Required**: Yes
- **Validation Rules**:
  - Must not be empty after stripping whitespace
  - Must be between 1-200 characters (inclusive)
  - Whitespace trimmed on assignment
- **Error Message**: "Title must be 1-200 characters and non-empty"

#### Description Field
- **Type**: `str | None`
- **Required**: No
- **Validation Rules**:
  - Optional (can be `None` or empty string)
  - If provided, max 1000 characters
  - Whitespace trimmed on assignment
- **Error Message**: "Description must be max 1000 characters"
- **Default**: `None` if not provided

#### Completed Field
- **Type**: `bool`
- **Required**: No
- **Validation Rules**:
  - Must be boolean (`True` or `False`)
  - Cannot be `None`
- **Default**: `False` (incomplete)
- **State Transitions**:
  - `False` → `True`: Task marked complete
  - `True` → `False`: Task marked incomplete

#### Created At Field
- **Type**: `datetime`
- **Required**: Yes
- **Generation**: Set once at task creation
- **Immutability**: Never changes after creation
- **Format**: UTC datetime, precision to seconds
- **Default**: `datetime.now()` at creation time

#### Updated At Field
- **Type**: `datetime`
- **Required**: Yes
- **Generation**: Set at creation, updated on any modification
- **Update Triggers**:
  - Task creation (initial value)
  - Title update
  - Description update
  - Completion status change (mark complete/incomplete/toggle)
- **Format**: UTC datetime, precision to seconds
- **Default**: `datetime.now()` at creation, refreshed on updates

### Validation Rules Summary

1. **Title Validation**:
   - Non-empty after whitespace trim
   - Length: 1-200 characters
   - Whitespace automatically trimmed

2. **Description Validation**:
   - Optional (None or empty string allowed)
   - If provided: max 1000 characters
   - Whitespace automatically trimmed

3. **ID Validation**:
   - Must be positive integer
   - Must be unique within repository
   - Auto-generated, not user-provided

4. **Timestamp Validation**:
   - Both timestamps must be datetime objects
   - `created_at` never changes
   - `updated_at` always reflects latest modification

### State Transitions

#### Task Lifecycle

```
[Created] → [Incomplete] → [Complete] → [Incomplete] → [Deleted]
   │            │             │              │
   └────────────┴─────────────┴──────────────┘
              (Can toggle completion)
```

#### Completion Status Transitions

```
False (Incomplete)
  │
  ├─ mark_complete() → True (Complete)
  │
  └─ toggle_completion() → True (Complete)

True (Complete)
  │
  ├─ mark_incomplete() → False (Incomplete)
  │
  └─ toggle_completion() → False (Incomplete)
```

### Methods

#### `to_dict() -> dict[str, Any]`
- **Purpose**: Convert task to dictionary for display/serialization
- **Returns**: Dictionary with all task fields
- **Use Case**: CLI display, testing, future JSON export

#### `update(title: str | None = None, description: str | None = None) -> None`
- **Purpose**: Update task title and/or description
- **Parameters**:
  - `title`: New title (None to skip)
  - `description`: New description (None to skip)
- **Behavior**:
  - Updates only provided fields
  - Trims whitespace
  - Refreshes `updated_at` timestamp
  - Validates new values
- **Raises**: `ValueError` if validation fails

#### `mark_complete() -> None`
- **Purpose**: Mark task as complete
- **Behavior**:
  - Sets `completed = True`
  - Updates `updated_at` timestamp
- **Idempotent**: Safe to call multiple times

#### `mark_incomplete() -> None`
- **Purpose**: Mark task as incomplete
- **Behavior**:
  - Sets `completed = False`
  - Updates `updated_at` timestamp
- **Idempotent**: Safe to call multiple times

#### `toggle_completion() -> None`
- **Purpose**: Toggle completion status
- **Behavior**:
  - If `completed = False` → sets to `True`
  - If `completed = True` → sets to `False`
  - Updates `updated_at` timestamp

## Collection: Task List

### Definition

**Name**: `Task List`  
**Type**: In-memory collection (Python `list[Task]` or `dict[int, Task]`)  
**Purpose**: Store all tasks for the current session  
**Location**: `TaskRepository` class

### Properties

- **Storage**: In-memory Python collection
- **Persistence**: Session-only (lost on program exit)
- **Ordering**: Maintains creation order (by ID)
- **Uniqueness**: Enforced by ID (no duplicate IDs)

### Operations

- **Add**: Insert new task with auto-incremented ID
- **Get by ID**: Retrieve task by unique ID
- **Get All**: Return all tasks in creation order
- **Update**: Modify existing task by ID
- **Delete**: Remove task by ID
- **Count**: Return total number of tasks

## Relationships

### Phase I Relationships

**None** - Phase I is intentionally simple with a single entity (Task). No relationships between entities exist.

### Future Phase Relationships

In later phases, relationships will be added:
- **Phase II**: Task → User (many-to-one)
- **Phase III**: Task → Conversation (many-to-one), Message → Conversation (many-to-one)
- **Phase V**: Task → Reminder (one-to-many), Task → Task (parent-child for recurring)

## Data Integrity Constraints

1. **ID Uniqueness**: Every task must have a unique ID
2. **ID Non-Reusability**: Deleted task IDs are never reused
3. **ID Auto-Increment**: IDs always increment, never decrement
4. **Timestamp Consistency**: `updated_at` >= `created_at` always
5. **Title Non-Empty**: Title cannot be empty or whitespace-only
6. **Description Length**: Description cannot exceed 1000 characters if provided

## Validation Summary

| Field | Validation | Error Message |
|-------|------------|---------------|
| `id` | Positive integer, unique | "Task ID must be positive" |
| `title` | 1-200 chars, non-empty | "Title must be 1-200 characters and non-empty" |
| `description` | Max 1000 chars if provided | "Description must be max 1000 characters" |
| `completed` | Boolean only | "Completed must be True or False" |
| `created_at` | Datetime, immutable | N/A (auto-set) |
| `updated_at` | Datetime, always >= created_at | N/A (auto-set) |

## Implementation Notes

### Python Dataclass

The Task entity will be implemented as a Python `@dataclass`:

```python
@dataclass
class Task:
    id: int
    title: str
    description: str | None
    completed: bool = False
    created_at: datetime = field(default_factory=datetime.now)
    updated_at: datetime = field(default_factory=datetime.now)
```

### Repository Storage

Tasks stored in `TaskRepository` using:
- **Option 1**: `list[Task]` - Simple, maintains order
- **Option 2**: `dict[int, Task]` - Fast ID lookup
- **Recommendation**: `dict[int, Task]` for O(1) lookups by ID

## Future Extensions (Not in Phase I)

The following fields will be added in later phases:
- `user_id` (Phase II)
- `priority` (Phase V)
- `due_date` (Phase V)
- `tags` (Phase V)
- `recurring` (Phase V)
- `parent_task_id` (Phase V)

These are documented here for reference but are **not** part of Phase I implementation.

