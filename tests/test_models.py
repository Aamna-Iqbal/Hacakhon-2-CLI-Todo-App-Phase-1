"""Tests for the Task dataclass model."""

import pytest
from todo.models import Task


class TestTask:
    """Test suite for Task dataclass."""

    def test_task_creation_with_all_fields(self) -> None:
        """Test creating a task with all fields specified."""
        task = Task(
            id=1,
            title="Buy groceries",
            description="Milk, eggs, bread",
            completed=True,
        )

        assert task.id == 1
        assert task.title == "Buy groceries"
        assert task.description == "Milk, eggs, bread"
        assert task.completed is True

    def test_task_creation_with_defaults(self) -> None:
        """Test that default values are applied correctly."""
        task = Task(id=1, title="Simple task")

        assert task.id == 1
        assert task.title == "Simple task"
        assert task.description == ""
        assert task.completed is False

    def test_task_description_default_empty_string(self) -> None:
        """Test that description defaults to empty string."""
        task = Task(id=1, title="Test")

        assert task.description == ""
        assert isinstance(task.description, str)

    def test_task_completed_default_false(self) -> None:
        """Test that completed defaults to False."""
        task = Task(id=1, title="Test")

        assert task.completed is False
        assert isinstance(task.completed, bool)

    def test_task_is_mutable(self) -> None:
        """Test that task fields can be modified."""
        task = Task(id=1, title="Original")

        task.title = "Updated"
        task.description = "New description"
        task.completed = True

        assert task.title == "Updated"
        assert task.description == "New description"
        assert task.completed is True

    def test_task_equality(self) -> None:
        """Test that two tasks with same values are equal."""
        task1 = Task(id=1, title="Test", description="Desc", completed=False)
        task2 = Task(id=1, title="Test", description="Desc", completed=False)

        assert task1 == task2

    def test_task_inequality(self) -> None:
        """Test that tasks with different values are not equal."""
        task1 = Task(id=1, title="Test")
        task2 = Task(id=2, title="Test")

        assert task1 != task2

    def test_task_repr(self) -> None:
        """Test that task has a string representation."""
        task = Task(id=1, title="Test")

        repr_str = repr(task)

        assert "Task" in repr_str
        assert "id=1" in repr_str
        assert "title='Test'" in repr_str
