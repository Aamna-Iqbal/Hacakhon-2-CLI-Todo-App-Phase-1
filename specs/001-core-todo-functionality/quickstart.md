# Quickstart: Core Todo Functionality

**Feature**: 001-core-todo-functionality
**Date**: 2025-12-29

## Prerequisites

- Python 3.13 or higher
- UV package manager

### Install UV (if not already installed)

```bash
# macOS/Linux
curl -LsSf https://astral.sh/uv/install.sh | sh

# Windows (PowerShell)
powershell -c "irm https://astral.sh/uv/install.ps1 | iex"
```

## Project Setup

### 1. Initialize Project

```bash
# Create project with UV
uv init todo-app
cd todo-app

# Or if project already exists
uv sync
```

### 2. Project Structure

Create the following directory structure:

```
todo-app/
├── pyproject.toml
├── README.md
├── src/
│   └── todo/
│       ├── __init__.py
│       ├── main.py
│       ├── models.py
│       ├── storage.py
│       └── cli.py
└── tests/
    ├── __init__.py
    ├── test_models.py
    ├── test_storage.py
    ├── test_cli.py
    └── test_integration.py
```

### 3. Configure pyproject.toml

```toml
[project]
name = "todo"
version = "0.1.0"
description = "Phase I - In-memory console todo application"
requires-python = ">=3.13"
dependencies = []

[project.scripts]
todo = "todo.main:main"

[tool.uv]
dev-dependencies = [
    "pytest>=8.0.0",
    "pytest-cov>=4.0.0",
]

[build-system]
requires = ["hatchling"]
build-backend = "hatchling.build"

[tool.hatch.build.targets.wheel]
packages = ["src/todo"]

[tool.pytest.ini_options]
testpaths = ["tests"]
python_files = ["test_*.py"]
python_functions = ["test_*"]
addopts = "-v --cov=src/todo --cov-report=term-missing"
```

## Development Workflow

### Run the Application

```bash
# Using UV run
uv run python -m todo.main

# Or after installation
uv run todo
```

### Run Tests

```bash
# All tests
uv run pytest

# With coverage report
uv run pytest --cov=src/todo --cov-report=term-missing

# Specific test file
uv run pytest tests/test_models.py

# Specific test
uv run pytest tests/test_models.py::test_task_creation
```

### Type Checking (optional but recommended)

```bash
# Add mypy as dev dependency
uv add --dev mypy

# Run type checker
uv run mypy src/todo
```

## TDD Workflow

Following constitution Principle V (Test-First Development):

### 1. Red Phase - Write Failing Test

```python
# tests/test_models.py
def test_task_creation():
    task = Task(id=1, title="Test task")
    assert task.id == 1
    assert task.title == "Test task"
    assert task.description == ""
    assert task.completed is False
```

```bash
uv run pytest tests/test_models.py::test_task_creation
# Expected: FAILED (Task not defined)
```

### 2. Green Phase - Implement Minimum Code

```python
# src/todo/models.py
from dataclasses import dataclass

@dataclass
class Task:
    id: int
    title: str
    description: str = ""
    completed: bool = False
```

```bash
uv run pytest tests/test_models.py::test_task_creation
# Expected: PASSED
```

### 3. Refactor Phase

- Add docstrings
- Improve naming
- Extract common patterns
- Keep tests green

## Manual Testing Checklist

### Add Task
```
todo> add
Title: Buy groceries
Description: Milk, eggs, bread
Task 1 created: "Buy groceries"
```

### List Tasks
```
todo> list
ID | Status | Title                | Description
---+--------+----------------------+--------------------------------
 1 | [ ]    | Buy groceries        | Milk, eggs, bread

1 task(s) total
```

### Mark Complete
```
todo> done 1
Task 1 marked as complete

todo> list
ID | Status | Title                | Description
---+--------+----------------------+--------------------------------
 1 | [x]    | Buy groceries        | Milk, eggs, bread
```

### Update Task
```
todo> update 1
Current title: Buy groceries
New title (Enter to keep): Get groceries
Current description: Milk, eggs, bread
New description (Enter to keep): Milk, eggs, bread, cheese
Task 1 updated
```

### Delete Task
```
todo> delete 1
Task 1 deleted

todo> list
No tasks found. Use 'add' to create a task.
```

### Exit
```
todo> quit
Goodbye!
```

## Troubleshooting

### "Module not found" Error

Ensure the package is properly installed:
```bash
uv pip install -e .
```

### Tests Not Found

Check pytest configuration in pyproject.toml and ensure test files follow `test_*.py` naming.

### Coverage Below 90%

Check uncovered lines:
```bash
uv run pytest --cov=src/todo --cov-report=html
# Open htmlcov/index.html in browser
```

## Next Steps

1. Implement models.py (Task dataclass)
2. Implement storage.py (TaskStore class)
3. Implement cli.py (command handlers)
4. Implement main.py (console loop)
5. Complete integration tests
6. Achieve ≥90% test coverage
