# CLI Commands Contract

**Feature**: 001-core-todo-functionality
**Date**: 2025-12-29
**Type**: Internal API (CLI command handlers)

## Overview

This document defines the contract for CLI command handlers. Since this is a console application (not a web API), contracts are defined as internal Python interfaces.

## Command Registry

| Command | Aliases | Arguments | Description |
|---------|---------|-----------|-------------|
| add | - | title, description | Create a new task |
| list | ls | - | Display all tasks |
| update | edit | id, [title], [description] | Update task fields |
| delete | rm, remove | id | Delete a task |
| done | complete | id | Mark task complete |
| undone | incomplete | id | Mark task incomplete |
| help | ? | - | Show available commands |
| quit | exit, q | - | Exit application |

## Command Handler Signatures

### Storage Interface

```python
class TaskStore:
    """In-memory task storage with CRUD operations."""

    def add(self, title: str, description: str = "") -> Task:
        """Create a new task with auto-generated ID.

        Args:
            title: Task title (1-100 chars, required)
            description: Task description (0-500 chars, optional)

        Returns:
            The newly created Task with assigned ID

        Raises:
            ValueError: If title is empty or exceeds 100 chars
        """
        ...

    def get(self, task_id: int) -> Task | None:
        """Retrieve a task by ID.

        Args:
            task_id: The task ID to look up

        Returns:
            The Task if found, None otherwise
        """
        ...

    def get_all(self) -> list[Task]:
        """Retrieve all tasks ordered by ID.

        Returns:
            List of all tasks, sorted by ID ascending
        """
        ...

    def update(self, task_id: int, title: str | None = None,
               description: str | None = None) -> Task:
        """Update a task's title and/or description.

        Args:
            task_id: The task ID to update
            title: New title (None = keep existing)
            description: New description (None = keep existing)

        Returns:
            The updated Task

        Raises:
            KeyError: If task_id not found
            ValueError: If title is empty or exceeds limits
        """
        ...

    def delete(self, task_id: int) -> Task:
        """Delete a task by ID.

        Args:
            task_id: The task ID to delete

        Returns:
            The deleted Task

        Raises:
            KeyError: If task_id not found
        """
        ...

    def mark_complete(self, task_id: int) -> Task:
        """Mark a task as complete.

        Args:
            task_id: The task ID to mark complete

        Returns:
            The updated Task

        Raises:
            KeyError: If task_id not found
        """
        ...

    def mark_incomplete(self, task_id: int) -> Task:
        """Mark a task as incomplete.

        Args:
            task_id: The task ID to mark incomplete

        Returns:
            The updated Task

        Raises:
            KeyError: If task_id not found
        """
        ...
```

### CLI Command Interface

```python
class CommandResult:
    """Result of a CLI command execution."""
    success: bool
    message: str
    should_exit: bool = False


def handle_add(store: TaskStore, args: list[str]) -> CommandResult:
    """Handle 'add' command - prompts for title and description."""
    ...

def handle_list(store: TaskStore, args: list[str]) -> CommandResult:
    """Handle 'list' command - displays all tasks."""
    ...

def handle_update(store: TaskStore, args: list[str]) -> CommandResult:
    """Handle 'update' command - prompts for new values."""
    ...

def handle_delete(store: TaskStore, args: list[str]) -> CommandResult:
    """Handle 'delete' command - removes task by ID."""
    ...

def handle_done(store: TaskStore, args: list[str]) -> CommandResult:
    """Handle 'done' command - marks task complete."""
    ...

def handle_undone(store: TaskStore, args: list[str]) -> CommandResult:
    """Handle 'undone' command - marks task incomplete."""
    ...

def handle_help(store: TaskStore, args: list[str]) -> CommandResult:
    """Handle 'help' command - shows available commands."""
    ...

def handle_quit(store: TaskStore, args: list[str]) -> CommandResult:
    """Handle 'quit' command - signals app termination."""
    ...
```

## Input/Output Contracts

### Welcome Message

```
=====================================
  Todo App - Phase I
=====================================
Type 'help' for available commands.

todo>
```

### Command Prompt

```
todo> _
```

### Success Messages

| Command | Message Format |
|---------|----------------|
| add | `Task {id} created: "{title}"` |
| update | `Task {id} updated` |
| delete | `Task {id} deleted` |
| done | `Task {id} marked as complete` |
| undone | `Task {id} marked as incomplete` |
| quit | `Goodbye!` |

### Error Messages

| Error Type | Message Format |
|------------|----------------|
| Empty title | `Error: Title cannot be empty` |
| Task not found | `Error: Task with ID {id} not found` |
| Invalid ID | `Error: Invalid ID. Please enter a number.` |
| Unknown command | `Unknown command. Type 'help' for available commands.` |
| Missing argument | `Usage: {command} {expected_args}` |

### List Output Format

```
ID | Status | Title                | Description
---+--------+----------------------+--------------------------------
 1 | [ ]    | Buy groceries        | Milk, eggs, bread...
 2 | [x]    | Complete homework    | Math assignment due Monday...

2 task(s) total
```

Empty state:
```
No tasks found. Use 'add' to create a task.
```

### Help Output Format

```
Available commands:
  add              - Add a new task
  list (ls)        - List all tasks
  update (edit)    - Update a task by ID
  delete (rm)      - Delete a task by ID
  done (complete)  - Mark task as complete
  undone           - Mark task as incomplete
  help (?)         - Show this help message
  quit (exit, q)   - Exit the application
```

## Validation Contracts

### Parse Command

```python
def parse_command(input_line: str) -> tuple[str, list[str]]:
    """Parse user input into command and arguments.

    Args:
        input_line: Raw user input

    Returns:
        Tuple of (command_name, arguments_list)
        - command_name is lowercase
        - arguments are stripped of whitespace

    Examples:
        "ADD" -> ("add", [])
        "delete 1" -> ("delete", ["1"])
        "  LIST  " -> ("list", [])
        "" -> ("", [])
    """
    ...
```

### Parse ID

```python
def parse_id(arg: str) -> int:
    """Parse and validate a task ID from string.

    Args:
        arg: String representation of task ID

    Returns:
        Validated positive integer ID

    Raises:
        ValueError: If arg is not a valid positive integer
    """
    ...
```
