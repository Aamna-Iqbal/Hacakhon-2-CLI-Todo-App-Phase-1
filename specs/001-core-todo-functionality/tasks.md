# Tasks: Core Todo Functionality

**Input**: Design documents from `/specs/001-core-todo-functionality/`
**Prerequisites**: plan.md (required), spec.md (required), research.md, data-model.md, contracts/

**Tests**: REQUIRED per constitution Principle V (Test-First Development with ≥90% coverage)

**Organization**: Tasks are grouped by user story to enable independent implementation and testing.

## Format: `[ID] [P?] [Story?] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (US1, US2, etc.)
- Paths use single project structure: `src/todo/`, `tests/`

---

## Phase 1: Setup (Project Infrastructure)

**Purpose**: Initialize Python project with UV package manager

- [x] T001 Create project directory structure per constitution (src/todo/, tests/)
- [x] T002 Create pyproject.toml with UV configuration, Python 3.13+ requirement, pytest dev dependency
- [x] T003 [P] Create src/todo/__init__.py with package version export
- [x] T004 [P] Create tests/__init__.py for test package initialization

**Checkpoint**: Project skeleton ready, `uv sync` succeeds

---

## Phase 2: Foundational (Task Model & Storage)

**Purpose**: Core data model and storage that ALL user stories depend on

**CRITICAL**: No user story can begin until Phase 2 is complete

### Tests for Foundation (TDD - Write First, Must Fail)

- [x] T005 [P] Create tests/test_models.py with Task dataclass tests:
  - Test task creation with all fields
  - Test default values (description="", completed=False)
  - Test type annotations are correct

- [x] T006 [P] Create tests/test_storage.py with TaskStore tests:
  - Test add_task returns Task with auto-incremented ID starting from 1
  - Test get_task by ID returns correct task
  - Test get_task with invalid ID returns None
  - Test get_all_tasks returns list sorted by ID
  - Test update_task modifies title/description
  - Test update_task with invalid ID raises KeyError
  - Test delete_task removes task and returns it
  - Test delete_task with invalid ID raises KeyError
  - Test mark_complete/mark_incomplete toggle completed flag
  - Test IDs are never reused after deletion

### Implementation for Foundation

- [x] T007 [P] Create src/todo/models.py with Task dataclass:
  - id: int, title: str, description: str = "", completed: bool = False
  - Full docstring per Google style
  - All type annotations

- [x] T008 Create src/todo/storage.py with TaskStore class:
  - _tasks: dict[int, Task] for O(1) lookup
  - _next_id: int starting at 1
  - add(title, description) -> Task
  - get(task_id) -> Task | None
  - get_all() -> list[Task]
  - update(task_id, title?, description?) -> Task (raises KeyError)
  - delete(task_id) -> Task (raises KeyError)
  - mark_complete(task_id) -> Task (raises KeyError)
  - mark_incomplete(task_id) -> Task (raises KeyError)
  - Full docstrings and type annotations

**Checkpoint**: `uv run pytest tests/test_models.py tests/test_storage.py` passes with ≥90% coverage on models.py and storage.py

---

## Phase 3: User Story 1 - Add a New Task (Priority: P1) MVP

**Goal**: Users can create tasks with title and optional description

**Independent Test**: Launch app, enter "add", provide title/description, verify task created with ID 1

### Tests for User Story 1 (TDD)

- [x] T009 [P] [US1] Add to tests/test_cli.py: test_handle_add_success
  - Verify task created with correct title/description
  - Verify confirmation message includes task ID

- [x] T010 [P] [US1] Add to tests/test_cli.py: test_handle_add_empty_title_error
  - Verify error message "Title cannot be empty"
  - Verify no task created

### Implementation for User Story 1

- [x] T011 [US1] Create src/todo/cli.py with handle_add function:
  - Prompt for title (required, 1-100 chars)
  - Prompt for description (optional, 0-500 chars)
  - Validate title not empty
  - Call storage.add()
  - Return success message with task ID
  - Full type annotations and docstring

**Checkpoint**: Can add tasks via handle_add(), tests pass

---

## Phase 4: User Story 2 - List All Tasks (Priority: P1) MVP

**Goal**: Users can view all tasks with ID, status, title, truncated description

**Independent Test**: Add sample tasks, call list, verify formatted output

### Tests for User Story 2 (TDD)

- [x] T012 [P] [US2] Add to tests/test_cli.py: test_handle_list_with_tasks
  - Verify output shows ID, status [ ]/[x], title, description truncated to 30 chars
  - Verify tasks ordered by ID ascending

- [x] T013 [P] [US2] Add to tests/test_cli.py: test_handle_list_empty
  - Verify message "No tasks found"

- [x] T014 [P] [US2] Add to tests/test_cli.py: test_truncate_description
  - Verify description > 30 chars shows "..." suffix
  - Verify description ≤ 30 chars shows full text

### Implementation for User Story 2

- [x] T015 [US2] Add truncate() helper function to src/todo/cli.py:
  - truncate(text: str, max_length: int = 30) -> str
  - Return text[:max_length-3] + "..." if too long

- [x] T016 [US2] Add handle_list() function to src/todo/cli.py:
  - Get all tasks from storage
  - Format as table: ID | Status | Title | Description
  - Use [ ] for incomplete, [x] for complete
  - Truncate description to 30 chars
  - Show "No tasks found" if empty
  - Show count at end

**Checkpoint**: Can list tasks with proper formatting, tests pass

---

## Phase 5: User Story 3 - Mark Task Complete/Incomplete (Priority: P2)

**Goal**: Users can toggle task completion status by ID

**Independent Test**: Add task, mark done, verify [x] in list, mark undone, verify [ ]

### Tests for User Story 3 (TDD)

- [x] T017 [P] [US3] Add to tests/test_cli.py: test_handle_done_success
  - Verify confirmation "Task {id} marked as complete"
  - Verify task.completed is True

- [x] T018 [P] [US3] Add to tests/test_cli.py: test_handle_undone_success
  - Verify confirmation "Task {id} marked as incomplete"
  - Verify task.completed is False

- [x] T019 [P] [US3] Add to tests/test_cli.py: test_handle_done_not_found
  - Verify error "Task with ID {id} not found"

### Implementation for User Story 3

- [x] T020 [US3] Add handle_done() function to src/todo/cli.py:
  - Parse task ID from argument
  - Validate ID is positive integer
  - Call storage.mark_complete()
  - Handle KeyError with "not found" message
  - Return success confirmation

- [x] T021 [US3] Add handle_undone() function to src/todo/cli.py:
  - Parse task ID from argument
  - Validate ID is positive integer
  - Call storage.mark_incomplete()
  - Handle KeyError with "not found" message
  - Return success confirmation

**Checkpoint**: Can mark tasks done/undone, tests pass

---

## Phase 6: User Story 4 - Update Existing Task (Priority: P2)

**Goal**: Users can modify task title and/or description by ID

**Independent Test**: Add task, update title, verify change in list

### Tests for User Story 4 (TDD)

- [x] T022 [P] [US4] Add to tests/test_cli.py: test_handle_update_both_fields
  - Verify both title and description updated
  - Verify confirmation "Task {id} updated"

- [x] T023 [P] [US4] Add to tests/test_cli.py: test_handle_update_title_only
  - Verify only title changed, description unchanged

- [x] T024 [P] [US4] Add to tests/test_cli.py: test_handle_update_description_only
  - Verify only description changed, title unchanged

- [x] T025 [P] [US4] Add to tests/test_cli.py: test_handle_update_not_found
  - Verify error "Task with ID {id} not found"

### Implementation for User Story 4

- [x] T026 [US4] Add handle_update() function to src/todo/cli.py:
  - Parse task ID from argument
  - Show current title, prompt for new (Enter to keep)
  - Show current description, prompt for new (Enter to keep)
  - Call storage.update() with non-None values only
  - Handle KeyError with "not found" message
  - Return success confirmation

**Checkpoint**: Can update tasks, tests pass

---

## Phase 7: User Story 5 - Delete a Task (Priority: P3)

**Goal**: Users can permanently remove a task by ID

**Independent Test**: Add task, delete by ID, verify not in list, verify new task gets ID 2

### Tests for User Story 5 (TDD)

- [x] T027 [P] [US5] Add to tests/test_cli.py: test_handle_delete_success
  - Verify confirmation "Task {id} deleted"
  - Verify task no longer in storage

- [x] T028 [P] [US5] Add to tests/test_cli.py: test_handle_delete_not_found
  - Verify error "Task with ID {id} not found"

### Implementation for User Story 5

- [x] T029 [US5] Add handle_delete() function to src/todo/cli.py:
  - Parse task ID from argument
  - Validate ID is positive integer
  - Call storage.delete()
  - Handle KeyError with "not found" message
  - Return success confirmation

**Checkpoint**: Can delete tasks, tests pass

---

## Phase 8: User Story 6 & 7 - Exit and Help (Priority: P3)

**Goal**: Users can exit gracefully and view available commands

**Independent Test**: Enter "quit" to exit, enter "help" to see commands

### Tests for User Story 6 & 7 (TDD)

- [x] T030 [P] [US6] Add to tests/test_cli.py: test_handle_quit
  - Verify returns should_exit=True
  - Verify message "Goodbye!"

- [x] T031 [P] [US7] Add to tests/test_cli.py: test_handle_help
  - Verify output includes all command names
  - Verify brief descriptions for each

### Implementation for User Story 6 & 7

- [x] T032 [US6] Add handle_quit() function to src/todo/cli.py:
  - Return CommandResult with should_exit=True, message="Goodbye!"

- [x] T033 [US7] Add handle_help() function to src/todo/cli.py:
  - Return formatted list of all commands with descriptions
  - Include: add, list, update, delete, done, undone, help, quit

**Checkpoint**: Help and quit commands work, tests pass

---

## Phase 9: Application Shell (Main Loop)

**Goal**: Complete REPL with welcome message, command dispatch, error handling

### Tests for Main Loop (TDD)

- [x] T034 [P] Add to tests/test_cli.py: test_parse_command
  - Verify "ADD" -> ("add", [])
  - Verify "delete 1" -> ("delete", ["1"])
  - Verify case-insensitive parsing
  - Verify empty input returns ("", [])

- [x] T035 [P] Add to tests/test_cli.py: test_unknown_command
  - Verify message "Unknown command. Type 'help' for available commands."

- [x] T036 [P] Create tests/test_integration.py with end-to-end tests:
  - Test full add-list cycle
  - Test add-update-done-delete workflow
  - Test error recovery (invalid ID then valid)
  - Test empty state handling

### Implementation for Main Loop

- [x] T037 Add parse_command() function to src/todo/cli.py:
  - Split input into command and arguments
  - Lowercase command for case-insensitive matching
  - Strip whitespace

- [x] T038 Add dispatch_command() function to src/todo/cli.py:
  - Map command names to handler functions
  - Support aliases (ls->list, rm->delete, etc.)
  - Return "Unknown command" for unrecognized input

- [x] T039 Create src/todo/main.py with main() function:
  - Print welcome message
  - Create TaskStore instance
  - While loop with "todo> " prompt
  - Parse and dispatch commands
  - Handle should_exit flag
  - Handle KeyboardInterrupt gracefully

**Checkpoint**: Full application runs, all integration tests pass

---

## Phase 10: Polish & Documentation

**Purpose**: Final quality assurance and documentation

- [x] T040 [P] Create README.md with:
  - Project description
  - Installation instructions (uv sync)
  - Usage examples for all commands
  - Development setup

- [x] T041 [P] Add edge case tests to test_cli.py:
  - Non-numeric ID handling
  - Title/description length limits
  - Whitespace trimming
  - Empty input handling

- [x] T042 Run full test suite and verify ≥90% coverage:
  - `uv run pytest --cov=src/todo --cov-report=term-missing`
  - Add tests for any uncovered lines

- [x] T043 Validate against quickstart.md manual testing checklist

- [x] T044 Final code review for:
  - All type annotations present
  - All docstrings complete
  - PEP 8 compliance
  - No external dependencies

**Checkpoint**: All success criteria from spec met, ready for delivery

---

## Dependencies & Execution Order

### Phase Dependencies

```
Phase 1 (Setup)
    ↓
Phase 2 (Foundation) ← CRITICAL GATE - blocks all user stories
    ↓
┌───────────────────────────────────────────────────────────┐
│  User Stories (can proceed in priority order or parallel) │
│  Phase 3 (US1) → Phase 4 (US2) → Phase 5 (US3) →         │
│  Phase 6 (US4) → Phase 7 (US5) → Phase 8 (US6/7)         │
└───────────────────────────────────────────────────────────┘
    ↓
Phase 9 (Main Loop) ← Requires all CLI handlers
    ↓
Phase 10 (Polish)
```

### User Story Dependencies

| Story | Depends On | Independent Test |
|-------|------------|------------------|
| US1 (Add) | Foundation only | Yes - can add tasks |
| US2 (List) | Foundation only | Yes - can list tasks |
| US3 (Mark) | Foundation only | Yes - can toggle status |
| US4 (Update) | Foundation only | Yes - can modify tasks |
| US5 (Delete) | Foundation only | Yes - can remove tasks |
| US6 (Quit) | None | Yes - can exit |
| US7 (Help) | None | Yes - can view help |

### Within Each Phase (TDD Order)

1. Write tests FIRST (must fail)
2. Implement minimum code to pass tests
3. Refactor while keeping tests green
4. Commit

### Parallel Opportunities

**Phase 1 (Setup):**
- T003 and T004 can run in parallel

**Phase 2 (Foundation):**
- T005 and T006 can run in parallel (test files)
- T007 can run in parallel with T005/T006

**User Story Phases:**
- All test tasks [P] within a story can run in parallel
- Different stories can be worked in parallel if team capacity allows

---

## Parallel Example: Phase 2 (Foundation)

```bash
# Write both test files in parallel:
# File 1: tests/test_models.py
# File 2: tests/test_storage.py

# Then implement models in parallel with storage:
# File 1: src/todo/models.py
# File 2: src/todo/storage.py (depends on models.py import)
```

## Parallel Example: User Story 1

```bash
# Write both tests in parallel:
# tests/test_cli.py::test_handle_add_success
# tests/test_cli.py::test_handle_add_empty_title_error

# Then implement:
# src/todo/cli.py::handle_add()
```

---

## Implementation Strategy

### MVP First (User Stories 1 + 2)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundation (CRITICAL)
3. Complete Phase 3: User Story 1 (Add)
4. Complete Phase 4: User Story 2 (List)
5. **VALIDATE**: Can add and view tasks independently
6. This is the minimum viable product

### Full Feature Delivery

1. Setup + Foundation → Core ready
2. US1 + US2 → MVP (can demo)
3. US3 + US4 → Enhanced CRUD (can demo)
4. US5 + US6 + US7 → Complete features
5. Main Loop → Full application
6. Polish → Production ready

---

## Task Summary

| Phase | Tasks | Test Tasks | Impl Tasks |
|-------|-------|------------|------------|
| 1: Setup | 4 | 0 | 4 |
| 2: Foundation | 4 | 2 | 2 |
| 3: US1 (Add) | 3 | 2 | 1 |
| 4: US2 (List) | 5 | 3 | 2 |
| 5: US3 (Mark) | 5 | 3 | 2 |
| 6: US4 (Update) | 5 | 4 | 1 |
| 7: US5 (Delete) | 3 | 2 | 1 |
| 8: US6/7 (Exit/Help) | 4 | 2 | 2 |
| 9: Main Loop | 6 | 3 | 3 |
| 10: Polish | 5 | 1 | 4 |
| **TOTAL** | **44** | **22** | **22** |

---

## Notes

- All tasks follow TDD: tests first, then implementation
- [P] = parallelizable (different files, no blocking dependencies)
- [USn] = maps to User Story n from spec.md
- Constitution requires ≥90% coverage - tracked in Phase 10
- Commit after each task or logical group
- Stop at any checkpoint to validate independently
