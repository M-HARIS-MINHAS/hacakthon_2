# Tasks: Phase I – Detailed Specifications: In-Memory Todo Console App

**Input**: Design documents from `/specs/002-phase1-detailed-specs/`  
**Prerequisites**: plan.md ✅, spec.md ✅, data-model.md ✅, contracts/cli-commands.md ✅, research.md ✅

**Tests**: Included - Specification requires >80% code coverage

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., [US1], [US2], [US3])
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- All paths use repository root as base

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 Create project directory structure (src/, tests/, specs/) at repository root
- [x] T002 Create pyproject.toml with Python 3.13+ requirement and dev dependencies (pytest, pytest-cov, mypy, black, ruff) at repository root
- [x] T003 [P] Create .gitignore file for Python projects at repository root
- [x] T004 [P] Create src/__init__.py file
- [x] T005 [P] Create tests/__init__.py file
- [x] T006 [P] Create src/models/__init__.py file
- [x] T007 [P] Create src/repository/__init__.py file
- [x] T008 [P] Create src/services/__init__.py file
- [x] T009 [P] Create src/cli/__init__.py file
- [x] T010 [P] Configure pytest.ini_options in pyproject.toml with testpaths=["tests"] and coverage settings
- [x] T011 [P] Configure mypy in pyproject.toml with python_version="3.13" and strict=true

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [x] T012 [P] Create Task model dataclass in src/models/task.py with all fields (id, title, description, completed, created_at, updated_at)
- [x] T013 [P] Implement Task validation methods (title 1-200 chars, description max 1000 chars) in src/models/task.py
- [x] T014 [P] Implement Task methods (to_dict, update, mark_complete, mark_incomplete, toggle_completion) in src/models/task.py
- [x] T015 [P] Create TaskRepository class with in-memory storage (dict[int, Task]) in src/repository/task_repository.py
- [x] T016 [P] Implement TaskRepository.add_task() method with auto-incrementing ID in src/repository/task_repository.py
- [x] T017 [P] Implement TaskRepository.get_task_by_id() method in src/repository/task_repository.py
- [x] T018 [P] Implement TaskRepository.get_all_tasks() method returning tasks in creation order in src/repository/task_repository.py
- [x] T019 [P] Implement TaskRepository.update_task() method in src/repository/task_repository.py
- [x] T020 [P] Implement TaskRepository.delete_task() method in src/repository/task_repository.py
- [x] T021 [P] Create unit tests for Task model validation in tests/test_models.py
- [x] T022 [P] Create unit tests for TaskRepository CRUD operations in tests/test_repository.py

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 – Add Tasks Easily (Priority: P1) 🎯 MVP

**Goal**: Users can quickly add a new task with a short title and optional description via the command-line interface.

**Independent Test**: Can a user create a valid task with minimal required input and confirm it appears with correct details?

### Tests for User Story 1 ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [x] T023 [P] [US1] Create unit test for TaskService.add_task() with valid input in tests/test_services.py
- [x] T024 [P] [US1] Create unit test for TaskService.add_task() with invalid title (empty) in tests/test_services.py
- [x] T025 [P] [US1] Create unit test for TaskService.add_task() with invalid title (too long) in tests/test_services.py
- [x] T026 [P] [US1] Create unit test for TaskService.add_task() with invalid description (too long) in tests/test_services.py
- [x] T027 [P] [US1] Create CLI test for 'add' command with valid input in tests/test_cli.py
- [x] T028 [P] [US1] Create CLI test for 'add' command with invalid input in tests/test_cli.py

### Implementation for User Story 1

- [x] T029 [US1] Create TaskService class with dependency injection (TaskRepository) in src/services/task_service.py
- [x] T030 [US1] Implement TaskService.add_task() method with title/description validation in src/services/task_service.py
- [x] T031 [US1] Implement TaskService.add_task() calling repository and returning Task in src/services/task_service.py
- [x] T032 [US1] Create Console CLI class with dependency injection (TaskService) in src/cli/console.py
- [x] T033 [US1] Implement Console.handle_add_task() method prompting for title and description in src/cli/console.py
- [x] T034 [US1] Implement Console.handle_add_task() calling TaskService and displaying success message in src/cli/console.py
- [x] T035 [US1] Implement Console.handle_add_task() error handling with user-friendly messages in src/cli/console.py
- [x] T036 [US1] Add 'add' and 'a' command routing in Console main loop in src/cli/console.py

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently. Users can add tasks via CLI.

---

## Phase 4: User Story 2 – View Tasks Clearly (Priority: P2)

**Goal**: Users can see all current tasks in a formatted, easily readable table including status, creation date, and truncated title/description.

**Independent Test**: Add several tasks and view the list; table displays correct columns, summary is accurate, and empty state message appears if none exist.

### Tests for User Story 2 ⚠️

- [x] T037 [P] [US2] Create unit test for TaskService.list_tasks() returning all tasks in tests/test_services.py
- [x] T038 [P] [US2] Create unit test for TaskService.list_tasks() with empty repository in tests/test_services.py
- [x] T039 [P] [US2] Create CLI test for 'list' command with tasks in tests/test_cli.py
- [x] T040 [P] [US2] Create CLI test for 'list' command with empty list in tests/test_cli.py

### Implementation for User Story 2

- [x] T041 [US2] Implement TaskService.list_tasks() method returning all tasks from repository in src/services/task_service.py
- [x] T042 [US2] Implement Console.format_task_table() method creating formatted table with borders in src/cli/console.py
- [x] T043 [US2] Implement Console.format_task_table() displaying ID, Title (truncated), Status (✓/☐), Created date in src/cli/console.py
- [x] T044 [US2] Implement Console.format_task_table() showing description on separate line if present in src/cli/console.py
- [x] T045 [US2] Implement Console.calculate_summary() method counting total, completed, pending tasks in src/cli/console.py
- [x] T046 [US2] Implement Console.handle_list_tasks() method calling service and displaying formatted table in src/cli/console.py
- [x] T047 [US2] Implement Console.handle_list_tasks() showing empty state message when no tasks exist in src/cli/console.py
- [x] T048 [US2] Add 'list' and 'l' command routing in Console main loop in src/cli/console.py

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently. Users can add and view tasks.

---

## Phase 5: User Story 3 – Mark Tasks Complete/Incomplete (Priority: P2)

**Goal**: Users can toggle (complete/incomplete) any task from the list by ID, with immediate feedback and status display.

**Independent Test**: Mark a task complete and then incomplete; status and last-updated time change appropriately.

### Tests for User Story 3 ⚠️

- [x] T049 [P] [US3] Create unit test for TaskService.mark_complete() with valid task ID in tests/test_services.py
- [x] T050 [P] [US3] Create unit test for TaskService.mark_complete() with invalid task ID in tests/test_services.py
- [x] T051 [P] [US3] Create unit test for TaskService.mark_complete() toggling completion status in tests/test_services.py
- [x] T052 [P] [US3] Create CLI test for 'complete' command with valid ID in tests/test_cli.py
- [x] T053 [P] [US3] Create CLI test for 'complete' command with invalid ID in tests/test_cli.py

### Implementation for User Story 3

- [x] T054 [US3] Implement TaskService.get_task_by_id() method with error handling in src/services/task_service.py
- [x] T055 [US3] Implement TaskService.mark_complete() method calling task.toggle_completion() in src/services/task_service.py
- [x] T056 [US3] Implement TaskService.mark_complete() validating task exists and raising error if not found in src/services/task_service.py
- [x] T057 [US3] Implement Console.handle_mark_complete() method prompting for task ID in src/cli/console.py
- [x] T058 [US3] Implement Console.handle_mark_complete() validating ID is positive integer in src/cli/console.py
- [x] T059 [US3] Implement Console.handle_mark_complete() calling service and displaying success with status in src/cli/console.py
- [x] T060 [US3] Implement Console.handle_mark_complete() error handling for invalid ID and not found in src/cli/console.py
- [x] T061 [US3] Add 'complete' and 'c' command routing in Console main loop in src/cli/console.py

**Checkpoint**: At this point, User Stories 1, 2, AND 3 should all work independently. Users can add, view, and mark tasks complete.

---

## Phase 6: User Story 4 – Update Task Details (Priority: P3)

**Goal**: Users can update a task's title and/or description, with option to leave either unchanged, and see confirmation of changes.

**Independent Test**: Update title, description, or both for any existing task and confirm before/after values and update timestamp are visible.

### Tests for User Story 4 ⚠️

- [x] T062 [P] [US4] Create unit test for TaskService.update_task() with title only in tests/test_services.py
- [x] T063 [P] [US4] Create unit test for TaskService.update_task() with description only in tests/test_services.py
- [x] T064 [P] [US4] Create unit test for TaskService.update_task() with both fields in tests/test_services.py
- [x] T065 [P] [US4] Create unit test for TaskService.update_task() with no changes (error) in tests/test_services.py
- [x] T066 [P] [US4] Create CLI test for 'update' command with valid input in tests/test_cli.py
- [x] T067 [P] [US4] Create CLI test for 'update' command with no changes in tests/test_cli.py

### Implementation for User Story 4

- [x] T068 [US4] Implement TaskService.update_task() method validating at least one field provided in src/services/task_service.py
- [x] T069 [US4] Implement TaskService.update_task() validating task exists and new values in src/services/task_service.py
- [x] T070 [US4] Implement TaskService.update_task() calling task.update() and repository.update_task() in src/services/task_service.py
- [x] T071 [US4] Implement Console.handle_update_task() method prompting for task ID in src/cli/console.py
- [x] T072 [US4] Implement Console.handle_update_task() displaying current values and prompting for new title/description in src/cli/console.py
- [x] T073 [US4] Implement Console.handle_update_task() showing before/after comparison in success message in src/cli/console.py
- [x] T074 [US4] Implement Console.handle_update_task() error handling for validation failures in src/cli/console.py
- [x] T075 [US4] Add 'update' and 'u' command routing in Console main loop in src/cli/console.py

**Checkpoint**: At this point, User Stories 1-4 should all work independently. Users can add, view, complete, and update tasks.

---

## Phase 7: User Story 5 – Delete Task Safely (Priority: P3)

**Goal**: Users can permanently remove a task by ID, but must confirm before deletion; only explicit confirmation proceeds.

**Independent Test**: Delete a task and ensure it no longer appears; cancel deletion and confirm the task remains unchanged.

### Tests for User Story 5 ⚠️

- [x] T076 [P] [US5] Create unit test for TaskService.delete_task() with valid task ID in tests/test_services.py
- [x] T077 [P] [US5] Create unit test for TaskService.delete_task() with invalid task ID in tests/test_services.py
- [x] T078 [P] [US5] Create CLI test for 'delete' command with confirmation 'yes' in tests/test_cli.py
- [x] T079 [P] [US5] Create CLI test for 'delete' command with confirmation 'no' in tests/test_cli.py
- [x] T080 [P] [US5] Create CLI test for 'delete' command with invalid ID in tests/test_cli.py

### Implementation for User Story 5

- [x] T081 [US5] Implement TaskService.delete_task() method validating task exists in src/services/task_service.py
- [x] T082 [US5] Implement TaskService.delete_task() calling repository.delete_task() in src/services/task_service.py
- [x] T083 [US5] Implement Console.handle_delete_task() method prompting for task ID in src/cli/console.py
- [x] T084 [US5] Implement Console.handle_delete_task() displaying task details before deletion in src/cli/console.py
- [x] T085 [US5] Implement Console.handle_delete_task() prompting for confirmation (yes/no) case-insensitive in src/cli/console.py
- [x] T086 [US5] Implement Console.handle_delete_task() only deleting on explicit 'yes' confirmation in src/cli/console.py
- [x] T087 [US5] Implement Console.handle_delete_task() showing cancellation message if not confirmed in src/cli/console.py
- [x] T088 [US5] Implement Console.handle_delete_task() error handling for invalid ID in src/cli/console.py
- [x] T089 [US5] Add 'delete' and 'd' command routing in Console main loop in src/cli/console.py

**Checkpoint**: At this point, all user stories (1-5) should work independently. Users can add, view, complete, update, and delete tasks.

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories and finalize the application

- [x] T090 [P] Implement Console.display_help() method showing all commands and aliases in src/cli/console.py
- [x] T091 [P] Implement Console.display_welcome() method showing welcome message in src/cli/console.py
- [x] T092 [P] Implement Console.display_goodbye() method showing goodbye message in src/cli/console.py
- [x] T093 [P] Implement Console.display_unknown_command_error() method for invalid commands in src/cli/console.py
- [x] T094 [P] Add 'help' and 'h' command routing in Console main loop in src/cli/console.py
- [x] T095 [P] Add 'quit', 'exit', 'q', 'x' command routing in Console main loop in src/cli/console.py
- [x] T096 Create main.py entry point initializing TaskRepository, TaskService, Console in src/main.py
- [x] T097 Implement main.py main loop calling Console.run() in src/main.py
- [x] T098 [P] Add comprehensive unit tests for all edge cases (empty strings, whitespace, negative IDs) in tests/test_models.py
- [x] T099 [P] Add comprehensive unit tests for all edge cases in tests/test_repository.py
- [x] T100 [P] Add comprehensive unit tests for all edge cases in tests/test_services.py
- [x] T101 [P] Add comprehensive CLI integration tests covering all command flows in tests/test_cli.py
- [x] T102 Run pytest with coverage to verify >80% code coverage requirement
- [x] T103 Run mypy type checking on all source files to verify type safety
- [x] T104 Create README.md with setup instructions and usage examples at repository root
- [x] T105 Create CLAUDE.md with Claude Code instructions for this project at repository root

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3-7)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Phase 8)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - Depends on US1 for testing (needs tasks to display)
- **User Story 3 (P2)**: Can start after Foundational (Phase 2) - Depends on US1 for testing (needs tasks to complete)
- **User Story 4 (P3)**: Can start after Foundational (Phase 2) - Depends on US1 for testing (needs tasks to update)
- **User Story 5 (P3)**: Can start after Foundational (Phase 2) - Depends on US1 for testing (needs tasks to delete)

**Note**: While stories can be implemented independently, testing benefits from having tasks created first (US1).

### Within Each User Story

- Tests (if included) MUST be written and FAIL before implementation
- Models before services (already done in Foundational phase)
- Services before CLI handlers
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, user stories can start in parallel (if team capacity allows)
- All tests for a user story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members
- Polish phase tasks marked [P] can run in parallel

---

## Parallel Example: User Story 1

```bash
# Launch all tests for User Story 1 together:
Task: T023 - Create unit test for TaskService.add_task() with valid input
Task: T024 - Create unit test for TaskService.add_task() with invalid title (empty)
Task: T025 - Create unit test for TaskService.add_task() with invalid title (too long)
Task: T026 - Create unit test for TaskService.add_task() with invalid description (too long)
Task: T027 - Create CLI test for 'add' command with valid input
Task: T028 - Create CLI test for 'add' command with invalid input

# Then launch implementation tasks (after tests fail):
Task: T029 - Create TaskService class
Task: T030 - Implement TaskService.add_task() validation
Task: T031 - Implement TaskService.add_task() repository call
Task: T032 - Create Console CLI class
Task: T033 - Implement Console.handle_add_task() prompting
Task: T034 - Implement Console.handle_add_task() success display
Task: T035 - Implement Console.handle_add_task() error handling
Task: T036 - Add 'add' command routing
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1 (Add Tasks)
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready

**MVP Deliverable**: Users can add tasks via CLI with validation and confirmation.

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Add User Story 4 → Test independently → Deploy/Demo
6. Add User Story 5 → Test independently → Deploy/Demo
7. Complete Polish phase → Final validation → Production ready

Each story adds value without breaking previous stories.

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1 (P1 - MVP)
   - Developer B: User Story 2 (P2)
   - Developer C: User Story 3 (P2)
3. After P1 and P2 stories complete:
   - Developer A: User Story 4 (P3)
   - Developer B: User Story 5 (P3)
   - Developer C: Polish phase
4. Stories complete and integrate independently

---

## Task Summary

- **Total Tasks**: 105
- **Setup Phase**: 11 tasks
- **Foundational Phase**: 11 tasks
- **User Story 1 (P1)**: 14 tasks (6 tests + 8 implementation)
- **User Story 2 (P2)**: 12 tasks (4 tests + 8 implementation)
- **User Story 3 (P2)**: 13 tasks (5 tests + 8 implementation)
- **User Story 4 (P3)**: 14 tasks (6 tests + 8 implementation)
- **User Story 5 (P3)**: 14 tasks (5 tests + 9 implementation)
- **Polish Phase**: 16 tasks

### Parallel Opportunities

- **Phase 1**: 8 parallel tasks
- **Phase 2**: 11 parallel tasks
- **Phase 3-7**: Tests can run in parallel within each story
- **Phase 8**: 12 parallel tasks

### Independent Test Criteria

- **US1**: Can create a valid task with minimal required input and confirm it appears with correct details
- **US2**: Add several tasks and view the list; table displays correct columns, summary is accurate, and empty state message appears if none exist
- **US3**: Mark a task complete and then incomplete; status and last-updated time change appropriately
- **US4**: Update title, description, or both for any existing task and confirm before/after values and update timestamp are visible
- **US5**: Delete a task and ensure it no longer appears; cancel deletion and confirm the task remains unchanged

### Suggested MVP Scope

**MVP = Phase 1 + Phase 2 + Phase 3 (User Story 1)**

This delivers a working task manager where users can add tasks via CLI. All subsequent stories enhance this foundation.

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence
- All file paths are relative to repository root
- Type hints required on all functions (mypy strict mode)
- Test coverage must exceed 80% (specification requirement)

