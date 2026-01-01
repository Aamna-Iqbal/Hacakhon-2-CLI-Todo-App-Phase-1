"""Integration tests for the todo application."""

import pytest
from unittest.mock import patch

from todo.storage import TaskStore
from todo.cli import (
    handle_add,
    handle_list,
    handle_done,
    handle_undone,
    handle_update,
    handle_delete,
    dispatch_command,
    parse_command,
)


class TestAddListCycle:
    """Test full add-list cycle."""

    def test_add_then_list_shows_task(self) -> None:
        """Test that added task appears in list."""
        store = TaskStore()

        with patch("builtins.input", side_effect=["Buy groceries", "Milk, eggs"]):
            add_result = handle_add(store, [])

        assert add_result.success is True

        list_result = handle_list(store, [])

        assert "Buy groceries" in list_result.message
        assert "Milk, eggs" in list_result.message
        assert "[ ]" in list_result.message

    def test_add_multiple_then_list_shows_all(self) -> None:
        """Test that multiple added tasks appear in list."""
        store = TaskStore()

        with patch("builtins.input", side_effect=["Task 1", "Desc 1"]):
            handle_add(store, [])

        with patch("builtins.input", side_effect=["Task 2", "Desc 2"]):
            handle_add(store, [])

        list_result = handle_list(store, [])

        assert "Task 1" in list_result.message
        assert "Task 2" in list_result.message
        assert "2 task(s) total" in list_result.message


class TestCompleteWorkflow:
    """Test complete add -> update -> mark done -> delete workflow."""

    def test_full_crud_workflow(self) -> None:
        """Test complete task lifecycle."""
        store = TaskStore()

        # Add task
        with patch("builtins.input", side_effect=["Original title", "Original desc"]):
            add_result = handle_add(store, [])
        assert add_result.success is True
        assert store.get(1) is not None

        # Update task
        with patch("builtins.input", side_effect=["Updated title", "Updated desc"]):
            update_result = handle_update(store, ["1"])
        assert update_result.success is True
        assert store.get(1).title == "Updated title"

        # Mark complete
        done_result = handle_done(store, ["1"])
        assert done_result.success is True
        assert store.get(1).completed is True

        # Verify in list
        list_result = handle_list(store, [])
        assert "[x]" in list_result.message
        assert "Updated title" in list_result.message

        # Mark incomplete
        undone_result = handle_undone(store, ["1"])
        assert undone_result.success is True
        assert store.get(1).completed is False

        # Delete task
        delete_result = handle_delete(store, ["1"])
        assert delete_result.success is True
        assert store.get(1) is None

        # Verify list is empty
        list_result = handle_list(store, [])
        assert "No tasks found" in list_result.message


class TestErrorRecovery:
    """Test error recovery scenarios."""

    def test_invalid_id_then_valid_operation(self) -> None:
        """Test that invalid ID error doesn't break subsequent operations."""
        store = TaskStore()

        with patch("builtins.input", side_effect=["Task 1", "Desc"]):
            handle_add(store, [])

        # Invalid operation
        result = handle_done(store, ["99"])
        assert result.success is False
        assert "not found" in result.message.lower()

        # Valid operation should still work
        result = handle_done(store, ["1"])
        assert result.success is True
        assert store.get(1).completed is True

    def test_empty_title_then_valid_add(self) -> None:
        """Test that empty title error allows retry."""
        store = TaskStore()

        # Invalid add with empty title
        with patch("builtins.input", side_effect=["", ""]):
            result = handle_add(store, [])
        assert result.success is False

        # Valid add should work
        with patch("builtins.input", side_effect=["Valid title", ""]):
            result = handle_add(store, [])
        assert result.success is True
        assert store.get(1).title == "Valid title"


class TestEmptyStateHandling:
    """Test operations on empty store."""

    def test_list_empty_store(self) -> None:
        """Test listing empty store."""
        store = TaskStore()

        result = handle_list(store, [])

        assert result.success is True
        assert "no tasks" in result.message.lower()

    def test_delete_from_empty_store(self) -> None:
        """Test deleting from empty store."""
        store = TaskStore()

        result = handle_delete(store, ["1"])

        assert result.success is False
        assert "not found" in result.message.lower()

    def test_done_on_empty_store(self) -> None:
        """Test marking done on empty store."""
        store = TaskStore()

        result = handle_done(store, ["1"])

        assert result.success is False
        assert "not found" in result.message.lower()


class TestIdNotReused:
    """Test that IDs are never reused after deletion."""

    def test_new_task_after_delete_gets_new_id(self) -> None:
        """Test that new task gets next sequential ID."""
        store = TaskStore()

        # Add and delete task 1
        with patch("builtins.input", side_effect=["Task 1", ""]):
            handle_add(store, [])
        handle_delete(store, ["1"])

        # Add new task should get ID 2
        with patch("builtins.input", side_effect=["Task 2", ""]):
            result = handle_add(store, [])

        assert "2" in result.message
        assert store.get(2) is not None
        assert store.get(1) is None


class TestCommandDispatch:
    """Test command dispatch integration."""

    def test_dispatch_add_list_workflow(self) -> None:
        """Test dispatching add and list commands."""
        store = TaskStore()

        with patch("builtins.input", side_effect=["Test task", "Description"]):
            result = dispatch_command(store, "add", [])
        assert result.success is True

        result = dispatch_command(store, "list", [])
        assert "Test task" in result.message

    def test_dispatch_with_parse_command(self) -> None:
        """Test parse_command with dispatch_command integration."""
        store = TaskStore()

        with patch("builtins.input", side_effect=["Task", ""]):
            cmd, args = parse_command("add")
            result = dispatch_command(store, cmd, args)
        assert result.success is True

        cmd, args = parse_command("done 1")
        result = dispatch_command(store, cmd, args)
        assert result.success is True
        assert store.get(1).completed is True
