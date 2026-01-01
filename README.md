# Todo App - Phase I

A simple in-memory console todo application built with Python 3.13+.

## Features

- **Add** tasks with title and optional description
- **List** all tasks with ID, status, title, and description
- **Update** task title and/or description
- **Delete** tasks by ID
- **Mark** tasks as complete or incomplete
- **Help** command to view all available commands

## Requirements

- Python 3.13 or higher
- UV package manager

## Installation

```bash
# Clone the repository
git clone <repository-url>
cd todo-app

# Install dependencies with UV
uv sync
```

## Usage

### Running the Application

```bash
# Using UV
uv run python -m todo.main

# Or using the installed script
uv run todo
```

### Available Commands

| Command | Aliases | Description |
|---------|---------|-------------|
| `add` | - | Add a new task (prompts for title and description) |
| `list` | `ls` | List all tasks |
| `update` | `edit` | Update a task by ID |
| `delete` | `rm`, `remove` | Delete a task by ID |
| `done` | `complete` | Mark a task as complete |
| `undone` | `incomplete` | Mark a task as incomplete |
| `help` | `?` | Show available commands |
| `quit` | `exit`, `q` | Exit the application |

### Example Session

```
=====================================
  Todo App - Phase I
=====================================
Type 'help' for available commands.

todo> add
Title: Buy groceries
Description: Milk, eggs, bread
Task 1 created: "Buy groceries"

todo> add
Title: Complete homework
Description: Math assignment
Task 2 created: "Complete homework"

todo> list
ID | Status | Title                | Description
---+--------+----------------------+--------------------------------
 1 | [ ]    | Buy groceries        | Milk, eggs, bread
 2 | [ ]    | Complete homework    | Math assignment

2 task(s) total

todo> done 1
Task 1 marked as complete.

todo> list
ID | Status | Title                | Description
---+--------+----------------------+--------------------------------
 1 | [x]    | Buy groceries        | Milk, eggs, bread
 2 | [ ]    | Complete homework    | Math assignment

2 task(s) total

todo> quit
Goodbye!
```

## Development

### Running Tests

```bash
# Run all tests with coverage
uv run pytest

# Run specific test file
uv run pytest tests/test_models.py

# Run with verbose output
uv run pytest -v
```

### Project Structure

```
todo-app/
├── pyproject.toml          # UV project configuration
├── README.md               # This file
├── src/
│   └── todo/
│       ├── __init__.py     # Package initialization
│       ├── main.py         # Application entry point
│       ├── models.py       # Task dataclass
│       ├── storage.py      # In-memory storage
│       └── cli.py          # CLI command handlers
└── tests/
    ├── __init__.py
    ├── test_models.py      # Task model tests
    ├── test_storage.py     # Storage tests
    ├── test_cli.py         # CLI handler tests
    └── test_integration.py # End-to-end tests
```

## Design Decisions

- **In-memory storage**: Data is not persisted between sessions (Phase I scope)
- **Auto-increment IDs**: Task IDs start at 1 and never reuse deleted IDs
- **Case-insensitive commands**: Commands work regardless of case (ADD, add, Add)
- **Standard library only**: No external runtime dependencies

## License

MIT
