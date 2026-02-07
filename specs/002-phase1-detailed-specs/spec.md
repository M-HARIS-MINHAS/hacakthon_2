# Feature Specification: Phase I – Detailed Specifications: In-Memory Todo Console App

**Feature Branch**: `002-phase1-detailed-specs`  
**Created**: 2025-12-05  
**Status**: Draft  
**Input**: User description: "# Phase I: Detailed Specifications"

## User Scenarios & Testing *(mandatory)*

### User Story 1 – Add Tasks Easily (Priority: P1)
Users need to quickly add a new task with a short title and optional description via the command-line interface.

**Why this priority**: Enables building usable lists—the fundamental value proposition for any task manager.

**Independent Test**: Can a user create a valid task with minimal required input and confirm it appears with correct details?

**Acceptance Scenarios**:
1. **Given** no tasks exist, **When** user adds a new task with valid title/description, **Then** the system stores, returns, and displays the task with confirmation including its ID.
2. **Given** user submits invalid title or overly long description, **When** task is created, **Then** a clear error is displayed and no task is created.

---

### User Story 2 – View Tasks Clearly (Priority: P2)
Users want to see all current tasks in a formatted, easily readable table including status, creation date, and truncated title/description.

**Why this priority**: Core for productivity; lets users easily review what needs doing and what’s complete.

**Independent Test**: Add several tasks and view the list; table displays correct columns, summary is accurate, and empty state message appears if none exist.

**Acceptance Scenarios**:
1. **Given** tasks exist, **When** user issues the 'list' command, **Then** tasks display in correct format, sorted by creation order, with status and summaries.
2. **Given** no tasks exist, **When** user lists tasks, **Then** a helpful empty-state message is shown.

---

### User Story 3 – Mark Tasks Complete/Incomplete (Priority: P2)
Users want to toggle (complete/incomplete) any task from the list by ID, with immediate feedback and status display.

**Why this priority**: Makes the list actionable and interactive; users can confidently track progress.

**Independent Test**: Mark a task complete and then incomplete; status and last-updated time change appropriately.

**Acceptance Scenarios**:
1. **Given** an incomplete task, **When** user marks it complete, **Then** status and updated time are changed and confirmation is displayed.
2. **Given** an already-completed task, **When** user marks it incomplete, **Then** completion flag clears, timestamp updates, and confirmation shows.
3. **Given** invalid or missing task ID, **When** user tries to toggle completion, **Then** a clear error is shown.

---

### User Story 4 – Update Task Details (Priority: P3)
Users can update a task’s title and/or description, with option to leave either unchanged, and see confirmation of changes.

**Why this priority**: Users frequently need to fix mistakes, clarify or expand tasks without re-entering information.

**Independent Test**: Update title, description, or both for any existing task and confirm before/after values and update timestamp are visible.

**Acceptance Scenarios**:
1. **Given** a listed task, **When** user updates the title only, **Then** only title changes and old/new values are confirmed.
2. **Given** a listed task, **When** user updates description only, **Then** only the description changes, confirmed by before/after display.
3. **Given** both fields left blank, **When** user attempts update, **Then** a helpful error prompts them to provide at least one change.

---

### User Story 5 – Delete Task Safely (Priority: P3)
Users want to permanently remove a task by ID, but must confirm before deletion; only explicit confirmation proceeds.

**Why this priority**: Prevents accidental data loss and gives users control and confidence.

**Independent Test**: Delete a task and ensure it no longer appears; cancel deletion and confirm the task remains unchanged.

**Acceptance Scenarios**:
1. **Given** an existing task, **When** the user initiates delete and confirms 'yes', **Then** task is deleted, ID is not reused, and feedback is provided.
2. **Given** the user initiates delete but does not explicitly confirm, **Then** the deletion is cancelled and task remains.
3. **Given** a non-existent/invalid ID, **When** delete is attempted, **Then** a clear error message is issued.

---

### Edge Cases
- What happens if user enters a negative, zero, or non-integer as a task ID? (System must error with clear message and ignore input)
- How are empty or whitespace-only titles/fields handled? (System trims and errors if invalid)
- What if description is omitted entirely? (Treated as None/empty, not required)
- How does the system handle multiple tasks with identical titles/descriptions? (Allowed; uniqueness by ID only)
- How does system behave when user cancels out of an operation (e.g., on delete or update)? (Operation gracefully aborted with safe message)
- Deleting last task: list should show empty state immediately
- Handling 200+ character titles or 1000+ character descriptions: system rejects with helpful error
- Attempt to update/delete/complete a nonexistent task: clear, non-crashing error

## Requirements *(mandatory)*

### Functional Requirements
- **FR-001**: Users MUST be able to add tasks with title and optional description
- **FR-002**: System MUST validate title to ensure it is 1-200 characters and non-empty
- **FR-003**: System MUST validate descriptions are ≤1000 characters
- **FR-004**: Users MUST be able to view all tasks in a formatted, easily scanable list
- **FR-005**: Users MUST be able to identify completion status and creation date from the list
- **FR-006**: Users MUST be able to mark a task as complete/incomplete with confirmation and status update
- **FR-007**: Users MUST be able to update a task’s title and/or description by ID
- **FR-008**: System MUST require confirmation for deletion, and only delete on explicit 'yes'
- **FR-009**: Users MUST be able to delete tasks permanently by ID; after deletion, ID is never reused
- **FR-010**: System MUST handle all errors (input validation, not found, cancellation) with clear, descriptive messages

### Assumptions
- All user input is via command-line/console
- User is not authenticated; single-user in-memory session
- Data persists for the session only—no permanent storage
- Timestamps are assumed to be UTC-formatted, to the second

### Key Entities 
- **Task**: An actionable item defined by a unique ID, title (required), optional description, completed status (bool), created_at (datetime), updated_at (datetime)
- **Task List**: In-memory collection of all user's tasks

## Success Criteria *(mandatory)*

### Measurable Outcomes
- **SC-001**: Users can create, update, complete, and delete tasks entirely from the CLI, and see immediate confirmation of each action
- **SC-002**: Validation errors, edge cases, and user mistakes are handled gracefully with user-facing error messages—no crashes or data loss in >99% of possible error paths
- **SC-003**: Task list, when displayed, always accurately reflects current in-memory data with ≥99% accuracy (manual test through add/delete/update cycles)
- **SC-004**: ≥95% of manual test scenarios pass on first attempt, including empty states, summary counts, and confirmation/cancellation flows
- **SC-005**: >80% code coverage by unit tests exercising all core requirements as described above
