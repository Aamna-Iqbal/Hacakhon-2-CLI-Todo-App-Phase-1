# Feature Specification: Core Todo Functionality

**Feature Branch**: `001-core-todo-functionality`
**Created**: 2025-12-29
**Status**: Draft
**Input**: User description: "Phase I in-memory Python console todo app with add, list, update, delete, mark complete/incomplete features"

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Add a New Task (Priority: P1)

As a user, I want to add a new task with a title and optional description so that I can track items I need to complete.

**Why this priority**: Creating tasks is the foundational action - without it, no other features can be used. This delivers immediate value by allowing users to capture their todos.

**Independent Test**: Can be fully tested by launching the app, entering the "add" command, providing title and description, and verifying the task is stored. Delivers the core value of capturing a todo item.

**Acceptance Scenarios**:

1. **Given** the app is running, **When** user enters "add" command with title "Buy groceries" and description "Milk, eggs, bread", **Then** system creates task with auto-incremented ID starting from 1 and confirms creation with message showing the new task ID
2. **Given** the app is running, **When** user enters "add" command with title "Quick note" and empty description, **Then** system creates task with empty description and confirms creation
3. **Given** the app is running, **When** user enters "add" command with empty title, **Then** system displays error message "Title cannot be empty" and does not create task

---

### User Story 2 - List All Tasks (Priority: P1)

As a user, I want to view all my tasks in a formatted list so that I can see what needs to be done and what's completed.

**Why this priority**: Viewing tasks is essential for task management - users need to see their tasks to take action on them. Tied with add as core functionality.

**Independent Test**: Can be fully tested by adding sample tasks, entering "list" command, and verifying the formatted output shows ID, status, title, and truncated description.

**Acceptance Scenarios**:

1. **Given** tasks exist in the system, **When** user enters "list" command, **Then** system displays all tasks showing ID, status ([ ] for incomplete, [x] for complete), title, and description truncated to 30 characters with "..." if longer
2. **Given** no tasks exist, **When** user enters "list" command, **Then** system displays message "No tasks found"
3. **Given** multiple tasks exist with varying completion status, **When** user enters "list" command, **Then** tasks are displayed in order of ID (oldest first)

---

### User Story 3 - Mark Task Complete/Incomplete (Priority: P2)

As a user, I want to mark tasks as complete or incomplete so that I can track my progress.

**Why this priority**: Marking completion is the core feedback mechanism for task management - essential for productivity tracking but requires tasks to exist first.

**Independent Test**: Can be fully tested by adding a task, marking it complete, verifying status change in list, then marking incomplete and verifying reversal.

**Acceptance Scenarios**:

1. **Given** an incomplete task with ID 1 exists, **When** user enters "done 1" or "complete 1" command, **Then** task status changes to complete and confirmation message shows "Task 1 marked as complete"
2. **Given** a complete task with ID 1 exists, **When** user enters "undone 1" or "incomplete 1" command, **Then** task status changes to incomplete and confirmation message shows "Task 1 marked as incomplete"
3. **Given** no task with ID 99 exists, **When** user enters "done 99" command, **Then** system displays error "Task with ID 99 not found"

---

### User Story 4 - Update Existing Task (Priority: P2)

As a user, I want to update a task's title or description so that I can correct mistakes or add details.

**Why this priority**: Updating tasks provides flexibility but is not essential for basic task tracking - users can delete and recreate if necessary.

**Independent Test**: Can be fully tested by adding a task, using update command to change title and/or description, and verifying changes appear in list.

**Acceptance Scenarios**:

1. **Given** task with ID 1 exists with title "Old title", **When** user enters "update 1" and provides new title "New title" and new description "Updated desc", **Then** task is updated and confirmation shows "Task 1 updated"
2. **Given** task with ID 1 exists, **When** user enters "update 1" and provides only new title (leaving description unchanged), **Then** only title is updated, description remains unchanged
3. **Given** task with ID 1 exists, **When** user enters "update 1" and provides only new description (leaving title unchanged), **Then** only description is updated, title remains unchanged
4. **Given** no task with ID 99 exists, **When** user enters "update 99", **Then** system displays error "Task with ID 99 not found"

---

### User Story 5 - Delete a Task (Priority: P3)

As a user, I want to delete a task so that I can remove items that are no longer relevant.

**Why this priority**: Deletion is useful but not critical for basic task tracking - users can mark tasks complete instead. Lower priority than core CRUD operations.

**Independent Test**: Can be fully tested by adding a task, deleting it by ID, and verifying it no longer appears in list.

**Acceptance Scenarios**:

1. **Given** task with ID 1 exists, **When** user enters "delete 1" command, **Then** task is permanently removed and confirmation shows "Task 1 deleted"
2. **Given** no task with ID 99 exists, **When** user enters "delete 99", **Then** system displays error "Task with ID 99 not found"
3. **Given** task with ID 1 is deleted, **When** user adds a new task, **Then** new task receives next sequential ID (not reusing deleted ID 1)

---

### User Story 6 - Exit Application (Priority: P3)

As a user, I want to exit the application gracefully so that I can end my session.

**Why this priority**: Essential for application lifecycle but trivial to implement - users could also Ctrl+C if necessary.

**Independent Test**: Can be fully tested by launching app and entering "quit" or "exit" command, verifying app terminates cleanly.

**Acceptance Scenarios**:

1. **Given** the app is running, **When** user enters "quit" command, **Then** app displays "Goodbye!" and terminates
2. **Given** the app is running, **When** user enters "exit" command, **Then** app displays "Goodbye!" and terminates

---

### User Story 7 - View Help (Priority: P3)

As a user, I want to see available commands so that I can learn how to use the application.

**Why this priority**: Helpful for discoverability but not essential - commands can be documented externally.

**Independent Test**: Can be fully tested by entering "help" command and verifying all available commands are displayed with brief descriptions.

**Acceptance Scenarios**:

1. **Given** the app is running, **When** user enters "help" command, **Then** system displays list of all available commands with brief descriptions

---

### Edge Cases

- What happens when user enters an unrecognized command? System displays "Unknown command. Type 'help' for available commands."
- What happens when user enters command with wrong number of arguments? System displays usage hint for that command.
- What happens when user enters non-numeric ID? System displays "Invalid ID. Please enter a number."
- What happens when description exceeds reasonable length (>500 chars)? System truncates at 500 characters with warning.
- What happens when title exceeds reasonable length (>100 chars)? System truncates at 100 characters with warning.
- How does system handle leading/trailing whitespace in input? System trims whitespace from titles and descriptions.
- What happens on empty input (just pressing Enter)? System redisplays prompt without error.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST allow users to add tasks with a required title (1-100 characters) and optional description (0-500 characters)
- **FR-002**: System MUST auto-increment task IDs starting from 1, never reusing deleted IDs within a session
- **FR-003**: System MUST display all tasks in a formatted list showing ID, completion status ([ ] or [x]), title, and description truncated to 30 characters
- **FR-004**: System MUST allow users to update task title and/or description by ID
- **FR-005**: System MUST allow users to delete tasks by ID with confirmation message
- **FR-006**: System MUST allow users to mark tasks as complete or incomplete by ID
- **FR-007**: System MUST persist all tasks in memory for the duration of the application session
- **FR-008**: System MUST provide case-insensitive command matching (e.g., "ADD", "Add", "add" all work)
- **FR-009**: System MUST display clear error messages for invalid operations (invalid ID, empty title, task not found)
- **FR-010**: System MUST provide a help command displaying all available commands with descriptions
- **FR-011**: System MUST provide quit/exit commands to terminate the application gracefully
- **FR-012**: System MUST display a welcome message and prompt when launched
- **FR-013**: System MUST handle invalid input gracefully without crashing

### Key Entities

- **Task**: Represents a single todo item with the following attributes:
  - ID: Unique auto-incremented positive integer identifier
  - Title: Required non-empty string (1-100 characters) describing the task
  - Description: Optional string (0-500 characters) providing additional details
  - Completed: Boolean status indicating whether the task is done (default: false)

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Users can add, view, update, delete, and toggle completion status of tasks within a single session
- **SC-002**: Users can complete any task management operation (add/update/delete/mark) in under 3 interactions (command + inputs + confirmation)
- **SC-003**: 100% of invalid inputs result in helpful error messages rather than application crashes
- **SC-004**: Users can view their complete task list in under 1 second regardless of number of tasks (up to 1000 tasks)
- **SC-005**: New users can discover all available commands within 10 seconds using the help command
- **SC-006**: Application starts and displays welcome prompt in under 2 seconds

## Assumptions

- Data persistence is in-memory only; all tasks are lost when application terminates (this is intentional for Phase I)
- Single user operation - no concurrent access considerations
- Console/terminal environment with standard input/output
- Task list ordering by ID is sufficient; no custom sorting required for Phase I
- Maximum 1000 tasks per session is acceptable for in-memory storage
- UTF-8 encoding supported for task titles and descriptions
