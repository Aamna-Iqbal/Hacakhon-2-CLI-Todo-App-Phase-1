"""Tests for the TaskStore in-memory storage."""

import pytest
from todo.models import Task
from todo.storage import TaskStore


class TestTaskStoreAdd:
    """Test suite for TaskStore.add() method."""

    def test_add_returns_task_with_id_starting_from_1(self) -> None:
        """Test that first task gets ID 1."""
        store = TaskStore()

        task = store.add("First task")

        assert task.id == 1
        assert task.title == "First task"

    def test_add_auto_increments_id(self) -> None:
        """Test that IDs auto-increment sequentially."""
        store = TaskStore()

        task1 = store.add("Task 1")
        task2 = store.add("Task 2")
        task3 = store.add("Task 3")

        assert task1.id == 1
        assert task2.id == 2
        assert task3.id == 3

    def test_add_with_description(self) -> None:
        """Test adding task with description."""
        store = TaskStore()

        task = store.add("Task", "Description")

        assert task.description == "Description"

    def test_add_without_description(self) -> None:
        """Test adding task without description defaults to empty."""
        store = TaskStore()

        task = store.add("Task")

        assert task.description == ""

    def test_add_task_is_incomplete_by_default(self) -> None:
        """Test that new tasks are incomplete."""
        store = TaskStore()

        task = store.add("Task")

        assert task.completed is False


class TestTaskStoreGet:
    """Test suite for TaskStore.get() method."""

    def test_get_returns_correct_task(self) -> None:
        """Test getting a task by ID."""
        store = TaskStore()
        store.add("Task 1")
        store.add("Task 2")

        task = store.get(2)

        assert task is not None
        assert task.id == 2
        assert task.title == "Task 2"

    def test_get_invalid_id_returns_none(self) -> None:
        """Test that getting non-existent ID returns None."""
        store = TaskStore()
        store.add("Task 1")

        result = store.get(999)

        assert result is None

    def test_get_empty_store_returns_none(self) -> None:
        """Test getting from empty store returns None."""
        store = TaskStore()

        result = store.get(1)

        assert result is None


class TestTaskStoreGetAll:
    """Test suite for TaskStore.get_all() method."""

    def test_get_all_returns_list_sorted_by_id(self) -> None:
        """Test that get_all returns tasks sorted by ID."""
        store = TaskStore()
        store.add("Task 1")
        store.add("Task 2")
        store.add("Task 3")

        tasks = store.get_all()

        assert len(tasks) == 3
        assert tasks[0].id == 1
        assert tasks[1].id == 2
        assert tasks[2].id == 3

    def test_get_all_empty_store_returns_empty_list(self) -> None:
        """Test that empty store returns empty list."""
        store = TaskStore()

        tasks = store.get_all()

        assert tasks == []
        assert isinstance(tasks, list)


class TestTaskStoreUpdate:
    """Test suite for TaskStore.update() method."""

    def test_update_title(self) -> None:
        """Test updating task title."""
        store = TaskStore()
        store.add("Original")

        updated = store.update(1, title="Updated")

        assert updated.title == "Updated"
        assert store.get(1).title == "Updated"

    def test_update_description(self) -> None:
        """Test updating task description."""
        store = TaskStore()
        store.add("Task", "Original desc")

        updated = store.update(1, description="New desc")

        assert updated.description == "New desc"
        assert store.get(1).description == "New desc"

    def test_update_both_fields(self) -> None:
        """Test updating both title and description."""
        store = TaskStore()
        store.add("Original", "Original desc")

        updated = store.update(1, title="New title", description="New desc")

        assert updated.title == "New title"
        assert updated.description == "New desc"

    def test_update_preserves_unspecified_fields(self) -> None:
        """Test that unspecified fields are preserved."""
        store = TaskStore()
        store.add("Original", "Keep this")

        store.update(1, title="Updated")

        task = store.get(1)
        assert task.description == "Keep this"

    def test_update_invalid_id_raises_keyerror(self) -> None:
        """Test that updating non-existent ID raises KeyError."""
        store = TaskStore()

        with pytest.raises(KeyError):
            store.update(999, title="Test")


class TestTaskStoreDelete:
    """Test suite for TaskStore.delete() method."""

    def test_delete_removes_task(self) -> None:
        """Test that delete removes task from store."""
        store = TaskStore()
        store.add("Task to delete")

        store.delete(1)

        assert store.get(1) is None

    def test_delete_returns_deleted_task(self) -> None:
        """Test that delete returns the deleted task."""
        store = TaskStore()
        store.add("Task to delete")

        deleted = store.delete(1)

        assert deleted.id == 1
        assert deleted.title == "Task to delete"

    def test_delete_invalid_id_raises_keyerror(self) -> None:
        """Test that deleting non-existent ID raises KeyError."""
        store = TaskStore()

        with pytest.raises(KeyError):
            store.delete(999)

    def test_ids_never_reused_after_deletion(self) -> None:
        """Test that deleted IDs are never reused."""
        store = TaskStore()
        store.add("Task 1")
        store.add("Task 2")
        store.delete(1)

        new_task = store.add("Task 3")

        assert new_task.id == 3
        assert store.get(1) is None


class TestTaskStoreMarkComplete:
    """Test suite for TaskStore.mark_complete() method."""

    def test_mark_complete_sets_completed_true(self) -> None:
        """Test marking task as complete."""
        store = TaskStore()
        store.add("Task")

        result = store.mark_complete(1)

        assert result.completed is True
        assert store.get(1).completed is True

    def test_mark_complete_invalid_id_raises_keyerror(self) -> None:
        """Test that marking non-existent ID raises KeyError."""
        store = TaskStore()

        with pytest.raises(KeyError):
            store.mark_complete(999)


class TestTaskStoreMarkIncomplete:
    """Test suite for TaskStore.mark_incomplete() method."""

    def test_mark_incomplete_sets_completed_false(self) -> None:
        """Test marking task as incomplete."""
        store = TaskStore()
        store.add("Task")
        store.mark_complete(1)

        result = store.mark_incomplete(1)

        assert result.completed is False
        assert store.get(1).completed is False

    def test_mark_incomplete_invalid_id_raises_keyerror(self) -> None:
        """Test that marking non-existent ID raises KeyError."""
        store = TaskStore()

        with pytest.raises(KeyError):
            store.mark_incomplete(999)
