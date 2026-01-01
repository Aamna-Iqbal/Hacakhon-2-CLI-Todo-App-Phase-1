# Data Model: Core Todo Functionality

**Feature**: 001-core-todo-functionality
**Date**: 2025-12-29
**Source**: spec.md Key Entities section + constitution.md

## Entities

### Task

The primary domain entity representing a single todo item.

| Field | Type | Constraints | Description |
|-------|------|-------------|-------------|
| id | int | Positive, unique, auto-increment | Unique identifier starting from 1, never reused |
| title | str | 1-100 characters, required | Brief description of what needs to be done |
| description | str | 0-500 characters, optional | Additional details about the task |
| completed | bool | Default: False | Completion status of the task |

**Implementation**: Python `@dataclass` (constitution mandate)

```python
from dataclasses import dataclass

@dataclass
class Task:
    """Represents a single todo item.

    Attributes:
        id: Unique auto-incremented identifier (1-based, never reused).
        title: Required task title (1-100 characters).
        description: Optional task description (0-500 characters).
        completed: Task completion status (default: False).
    """
    id: int
    title: str
    description: str = ""
    completed: bool = False
```

### TaskStore

The in-memory persistence layer for Task entities.

| Field | Type | Description |
|-------|------|-------------|
| _tasks | dict[int, Task] | ID-to-Task mapping for O(1) lookup |
| _next_id | int | Counter for next task ID (starts at 1) |

**Responsibilities**:
- CRUD operations on Task entities
- ID generation (auto-increment, never reuse)
- Task existence validation

```python
class TaskStore:
    """In-memory storage for Task entities.

    Provides CRUD operations with O(1) lookup by ID.
    IDs auto-increment from 1 and are never reused.
    """
    _tasks: dict[int, Task]
    _next_id: int
```

## Validation Rules

### Title Validation

| Rule | Constraint | Error Message |
|------|------------|---------------|
| Required | len(title) >= 1 | "Title cannot be empty" |
| Max Length | len(title) <= 100 | "Title exceeds 100 characters (truncated)" |
| Whitespace | title.strip() | Trim leading/trailing whitespace |

### Description Validation

| Rule | Constraint | Error Message |
|------|------------|---------------|
| Optional | len(description) >= 0 | N/A (empty allowed) |
| Max Length | len(description) <= 500 | "Description exceeds 500 characters (truncated)" |
| Whitespace | description.strip() | Trim leading/trailing whitespace |

### ID Validation

| Rule | Constraint | Error Message |
|------|------------|---------------|
| Type | isinstance(id, int) | "Invalid ID. Please enter a number." |
| Positive | id > 0 | "Invalid ID. Please enter a positive number." |
| Exists | id in _tasks | "Task with ID {id} not found" |

## State Transitions

### Task Lifecycle

```
[Created] --> [Active/Incomplete] --> [Completed]
                     ^                    |
                     |                    |
                     +--------------------+
                     (mark incomplete)
```

### ID Counter Lifecycle

```
_next_id = 1  (initial)
     |
     v
add_task() --> _next_id += 1 (always increment)
     |
     v
delete_task() --> no change to _next_id (IDs never reused)
```

## Relationships

```
TaskStore (1) ----contains----> (*) Task
    |
    +-- _tasks: dict[int, Task]
    +-- _next_id: int
```

- One TaskStore instance per application session
- TaskStore owns all Task instances
- Tasks are identified by unique integer ID
- No relationships between Task entities (flat structure)

## Display Formatting

### List View Format

```
ID | Status | Title                | Description
---+--------+----------------------+--------------------------------
 1 | [ ]    | Buy groceries        | Milk, eggs, bread...
 2 | [x]    | Complete homework    | Math assignment due Monday...
```

- Status: `[ ]` = incomplete, `[x]` = complete
- Description: Truncated to 30 characters with "..." suffix if longer
- ID: Right-aligned, minimum 2 characters width

### Truncation Rule

```python
def truncate(text: str, max_length: int = 30) -> str:
    if len(text) <= max_length:
        return text
    return text[:max_length - 3] + "..."
```

## Future Extensibility Notes

For future phases, the data model can be extended:

1. **Persistence (Phase II)**: Add `created_at`, `updated_at` timestamps
2. **Categories (Phase III)**: Add `category: str | None` field
3. **Priority (Phase III)**: Add `priority: int` field (1-5)
4. **Due Dates (Phase IV)**: Add `due_date: date | None` field

The current design keeps Task as a simple dataclass that can be easily serialized to JSON, SQLite, or other persistence formats.
