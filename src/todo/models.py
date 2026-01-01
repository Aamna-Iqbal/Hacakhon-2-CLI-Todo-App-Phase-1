"""Task model definition.

This module contains the Task dataclass which represents a single todo item
in the application.
"""

from dataclasses import dataclass


@dataclass
class Task:
    """Represents a single todo item.

    A task has a unique identifier, a title, an optional description,
    and a completion status. Tasks are created as incomplete by default.

    Attributes:
        id: Unique auto-incremented identifier (1-based, never reused).
        title: Required task title (1-100 characters).
        description: Optional task description (0-500 characters).
        completed: Task completion status (default: False).

    Example:
        >>> task = Task(id=1, title="Buy groceries", description="Milk, eggs")
        >>> task.completed
        False
        >>> task.completed = True
        >>> task.completed
        True
    """

    id: int
    title: str
    description: str = ""
    completed: bool = False
