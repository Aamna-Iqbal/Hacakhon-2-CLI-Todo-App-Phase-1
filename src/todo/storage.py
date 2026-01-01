"""In-memory storage for Task entities.

This module provides the TaskStore class which manages Task entities
in memory with CRUD operations and O(1) lookup by ID.
"""

from todo.models import Task


class TaskStore:
    """In-memory storage for Task entities.

    Provides CRUD operations with O(1) lookup by ID. IDs auto-increment
    from 1 and are never reused, even after deletion.

    Attributes:
        _tasks: Internal dictionary mapping task IDs to Task objects.
        _next_id: Counter for the next task ID to assign.

    Example:
        >>> store = TaskStore()
        >>> task = store.add("Buy groceries", "Milk, eggs")
        >>> task.id
        1
        >>> store.get(1).title
        'Buy groceries'
    """

    def __init__(self) -> None:
        """Initialize an empty TaskStore."""
        self._tasks: dict[int, Task] = {}
        self._next_id: int = 1

    def add(self, title: str, description: str = "") -> Task:
        """Create a new task with auto-generated ID.

        Args:
            title: The task title (required, 1-100 characters).
            description: The task description (optional, 0-500 characters).

        Returns:
            The newly created Task with assigned ID.

        Example:
            >>> store = TaskStore()
            >>> task = store.add("Buy groceries", "Milk, eggs")
            >>> task.id
            1
        """
        task = Task(
            id=self._next_id,
            title=title,
            description=description,
            completed=False,
        )
        self._tasks[self._next_id] = task
        self._next_id += 1
        return task

    def get(self, task_id: int) -> Task | None:
        """Retrieve a task by ID.

        Args:
            task_id: The task ID to look up.

        Returns:
            The Task if found, None otherwise.

        Example:
            >>> store = TaskStore()
            >>> store.add("Test")
            >>> store.get(1).title
            'Test'
            >>> store.get(999) is None
            True
        """
        return self._tasks.get(task_id)

    def get_all(self) -> list[Task]:
        """Retrieve all tasks ordered by ID.

        Returns:
            List of all tasks, sorted by ID ascending.
            Returns an empty list if no tasks exist.

        Example:
            >>> store = TaskStore()
            >>> store.add("Task 1")
            >>> store.add("Task 2")
            >>> [t.title for t in store.get_all()]
            ['Task 1', 'Task 2']
        """
        return sorted(self._tasks.values(), key=lambda t: t.id)

    def update(
        self,
        task_id: int,
        title: str | None = None,
        description: str | None = None,
    ) -> Task:
        """Update a task's title and/or description.

        Args:
            task_id: The task ID to update.
            title: New title (None to keep existing).
            description: New description (None to keep existing).

        Returns:
            The updated Task.

        Raises:
            KeyError: If task_id is not found.

        Example:
            >>> store = TaskStore()
            >>> store.add("Original")
            >>> store.update(1, title="Updated").title
            'Updated'
        """
        if task_id not in self._tasks:
            raise KeyError(f"Task with ID {task_id} not found")

        task = self._tasks[task_id]
        if title is not None:
            task.title = title
        if description is not None:
            task.description = description
        return task

    def delete(self, task_id: int) -> Task:
        """Delete a task by ID.

        Args:
            task_id: The task ID to delete.

        Returns:
            The deleted Task.

        Raises:
            KeyError: If task_id is not found.

        Example:
            >>> store = TaskStore()
            >>> store.add("To delete")
            >>> deleted = store.delete(1)
            >>> store.get(1) is None
            True
        """
        if task_id not in self._tasks:
            raise KeyError(f"Task with ID {task_id} not found")

        return self._tasks.pop(task_id)

    def mark_complete(self, task_id: int) -> Task:
        """Mark a task as complete.

        Args:
            task_id: The task ID to mark complete.

        Returns:
            The updated Task.

        Raises:
            KeyError: If task_id is not found.

        Example:
            >>> store = TaskStore()
            >>> store.add("Task")
            >>> store.mark_complete(1).completed
            True
        """
        if task_id not in self._tasks:
            raise KeyError(f"Task with ID {task_id} not found")

        self._tasks[task_id].completed = True
        return self._tasks[task_id]

    def mark_incomplete(self, task_id: int) -> Task:
        """Mark a task as incomplete.

        Args:
            task_id: The task ID to mark incomplete.

        Returns:
            The updated Task.

        Raises:
            KeyError: If task_id is not found.

        Example:
            >>> store = TaskStore()
            >>> store.add("Task")
            >>> store.mark_complete(1)
            >>> store.mark_incomplete(1).completed
            False
        """
        if task_id not in self._tasks:
            raise KeyError(f"Task with ID {task_id} not found")

        self._tasks[task_id].completed = False
        return self._tasks[task_id]
