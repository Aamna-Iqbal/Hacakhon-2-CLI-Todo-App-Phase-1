"""Tests for CLI command handlers."""

import pytest
from unittest.mock import patch
from io import StringIO

from todo.storage import TaskStore
from todo.cli import (
    truncate,
    parse_command,
    handle_add,
    handle_list,
    handle_done,
    handle_undone,
    handle_update,
    handle_delete,
    handle_help,
    handle_quit,
    dispatch_command,
    CommandResult,
)


class TestTruncate:
    """Test suite for truncate helper function."""

    def test_truncate_short_text_unchanged(self) -> None:
        """Test that text shorter than max_length is unchanged."""
        result = truncate("Short text", max_length=30)
        assert result == "Short text"

    def test_truncate_exact_length_unchanged(self) -> None:
        """Test that text exactly at max_length is unchanged."""
        text = "x" * 30
        result = truncate(text, max_length=30)
        assert result == text

    def test_truncate_long_text_adds_ellipsis(self) -> None:
        """Test that long text is truncated with ellipsis."""
        text = "This is a very long description that exceeds the limit"
        result = truncate(text, max_length=30)
        assert len(result) == 30
        assert result.endswith("...")

    def test_truncate_empty_string(self) -> None:
        """Test that empty string returns empty string."""
        result = truncate("", max_length=30)
        assert result == ""

    def test_truncate_custom_length(self) -> None:
        """Test truncate with custom max_length."""
        result = truncate("Hello World", max_length=8)
        assert result == "Hello..."
        assert len(result) == 8


class TestParseCommand:
    """Test suite for parse_command function."""

    def test_parse_simple_command(self) -> None:
        """Test parsing a simple command."""
        cmd, args = parse_command("list")
        assert cmd == "list"
        assert args == []

    def test_parse_command_with_args(self) -> None:
        """Test parsing command with arguments."""
        cmd, args = parse_command("delete 1")
        assert cmd == "delete"
        assert args == ["1"]

    def test_parse_command_case_insensitive(self) -> None:
        """Test that command parsing is case-insensitive."""
        cmd, args = parse_command("ADD")
        assert cmd == "add"

        cmd, args = parse_command("LiSt")
        assert cmd == "list"

    def test_parse_command_strips_whitespace(self) -> None:
        """Test that whitespace is stripped."""
        cmd, args = parse_command("  list  ")
        assert cmd == "list"

    def test_parse_empty_input(self) -> None:
        """Test parsing empty input."""
        cmd, args = parse_command("")
        assert cmd == ""
        assert args == []

    def test_parse_whitespace_only(self) -> None:
        """Test parsing whitespace-only input."""
        cmd, args = parse_command("   ")
        assert cmd == ""
        assert args == []

    def test_parse_multiple_args(self) -> None:
        """Test parsing command with multiple arguments."""
        cmd, args = parse_command("update 1 new title")
        assert cmd == "update"
        assert args == ["1", "new", "title"]


class TestHandleAdd:
    """Test suite for handle_add command."""

    def test_handle_add_success(self) -> None:
        """Test successful task creation."""
        store = TaskStore()

        with patch("builtins.input", side_effect=["Buy groceries", "Milk, eggs"]):
            result = handle_add(store, [])

        assert result.success is True
        assert "1" in result.message
        assert "Buy groceries" in result.message
        task = store.get(1)
        assert task is not None
        assert task.title == "Buy groceries"
        assert task.description == "Milk, eggs"

    def test_handle_add_empty_description(self) -> None:
        """Test adding task with empty description."""
        store = TaskStore()

        with patch("builtins.input", side_effect=["Task title", ""]):
            result = handle_add(store, [])

        assert result.success is True
        task = store.get(1)
        assert task.description == ""

    def test_handle_add_empty_title_error(self) -> None:
        """Test that empty title produces error."""
        store = TaskStore()

        with patch("builtins.input", side_effect=["", "Description"]):
            result = handle_add(store, [])

        assert result.success is False
        assert "cannot be empty" in result.message.lower()
        assert store.get(1) is None

    def test_handle_add_whitespace_title_error(self) -> None:
        """Test that whitespace-only title produces error."""
        store = TaskStore()

        with patch("builtins.input", side_effect=["   ", "Description"]):
            result = handle_add(store, [])

        assert result.success is False
        assert "cannot be empty" in result.message.lower()


class TestHandleList:
    """Test suite for handle_list command."""

    def test_handle_list_with_tasks(self) -> None:
        """Test listing tasks with proper format."""
        store = TaskStore()
        store.add("Task 1", "Description 1")
        store.add("Task 2", "Description 2")

        result = handle_list(store, [])

        assert result.success is True
        assert "Task 1" in result.message
        assert "Task 2" in result.message
        assert "[ ]" in result.message  # Incomplete status

    def test_handle_list_shows_completion_status(self) -> None:
        """Test that list shows correct completion status."""
        store = TaskStore()
        store.add("Incomplete task")
        store.add("Complete task")
        store.mark_complete(2)

        result = handle_list(store, [])

        assert "[ ]" in result.message  # Incomplete
        assert "[x]" in result.message  # Complete

    def test_handle_list_empty(self) -> None:
        """Test listing empty store."""
        store = TaskStore()

        result = handle_list(store, [])

        assert result.success is True
        assert "no tasks" in result.message.lower()

    def test_handle_list_truncates_description(self) -> None:
        """Test that long descriptions are truncated."""
        store = TaskStore()
        long_desc = "A" * 50
        store.add("Task", long_desc)

        result = handle_list(store, [])

        assert "..." in result.message
        assert long_desc not in result.message

    def test_handle_list_shows_count(self) -> None:
        """Test that list shows task count."""
        store = TaskStore()
        store.add("Task 1")
        store.add("Task 2")

        result = handle_list(store, [])

        assert "2" in result.message


class TestHandleDone:
    """Test suite for handle_done command."""

    def test_handle_done_success(self) -> None:
        """Test marking task as complete."""
        store = TaskStore()
        store.add("Task")

        result = handle_done(store, ["1"])

        assert result.success is True
        assert "complete" in result.message.lower()
        assert store.get(1).completed is True

    def test_handle_done_not_found(self) -> None:
        """Test marking non-existent task."""
        store = TaskStore()

        result = handle_done(store, ["99"])

        assert result.success is False
        assert "not found" in result.message.lower()

    def test_handle_done_invalid_id(self) -> None:
        """Test marking with non-numeric ID."""
        store = TaskStore()

        result = handle_done(store, ["abc"])

        assert result.success is False
        assert "invalid" in result.message.lower()

    def test_handle_done_missing_id(self) -> None:
        """Test marking without ID argument."""
        store = TaskStore()

        result = handle_done(store, [])

        assert result.success is False


class TestHandleUndone:
    """Test suite for handle_undone command."""

    def test_handle_undone_success(self) -> None:
        """Test marking task as incomplete."""
        store = TaskStore()
        store.add("Task")
        store.mark_complete(1)

        result = handle_undone(store, ["1"])

        assert result.success is True
        assert "incomplete" in result.message.lower()
        assert store.get(1).completed is False

    def test_handle_undone_not_found(self) -> None:
        """Test unmarking non-existent task."""
        store = TaskStore()

        result = handle_undone(store, ["99"])

        assert result.success is False
        assert "not found" in result.message.lower()


class TestHandleUpdate:
    """Test suite for handle_update command."""

    def test_handle_update_both_fields(self) -> None:
        """Test updating both title and description."""
        store = TaskStore()
        store.add("Original", "Original desc")

        with patch("builtins.input", side_effect=["New title", "New desc"]):
            result = handle_update(store, ["1"])

        assert result.success is True
        assert "updated" in result.message.lower()
        task = store.get(1)
        assert task.title == "New title"
        assert task.description == "New desc"

    def test_handle_update_title_only(self) -> None:
        """Test updating only title (keep description)."""
        store = TaskStore()
        store.add("Original", "Keep this")

        with patch("builtins.input", side_effect=["New title", ""]):
            result = handle_update(store, ["1"])

        assert result.success is True
        task = store.get(1)
        assert task.title == "New title"
        assert task.description == "Keep this"

    def test_handle_update_description_only(self) -> None:
        """Test updating only description (keep title)."""
        store = TaskStore()
        store.add("Keep this", "Original")

        with patch("builtins.input", side_effect=["", "New desc"]):
            result = handle_update(store, ["1"])

        assert result.success is True
        task = store.get(1)
        assert task.title == "Keep this"
        assert task.description == "New desc"

    def test_handle_update_not_found(self) -> None:
        """Test updating non-existent task."""
        store = TaskStore()

        result = handle_update(store, ["99"])

        assert result.success is False
        assert "not found" in result.message.lower()

    def test_handle_update_invalid_id(self) -> None:
        """Test updating with non-numeric ID."""
        store = TaskStore()

        result = handle_update(store, ["abc"])

        assert result.success is False


class TestHandleDelete:
    """Test suite for handle_delete command."""

    def test_handle_delete_success(self) -> None:
        """Test deleting a task."""
        store = TaskStore()
        store.add("To delete")

        result = handle_delete(store, ["1"])

        assert result.success is True
        assert "deleted" in result.message.lower()
        assert store.get(1) is None

    def test_handle_delete_not_found(self) -> None:
        """Test deleting non-existent task."""
        store = TaskStore()

        result = handle_delete(store, ["99"])

        assert result.success is False
        assert "not found" in result.message.lower()

    def test_handle_delete_invalid_id(self) -> None:
        """Test deleting with non-numeric ID."""
        store = TaskStore()

        result = handle_delete(store, ["abc"])

        assert result.success is False


class TestHandleHelp:
    """Test suite for handle_help command."""

    def test_handle_help_shows_all_commands(self) -> None:
        """Test that help shows all available commands."""
        store = TaskStore()

        result = handle_help(store, [])

        assert result.success is True
        assert "add" in result.message.lower()
        assert "list" in result.message.lower()
        assert "update" in result.message.lower()
        assert "delete" in result.message.lower()
        assert "done" in result.message.lower()
        assert "undone" in result.message.lower()
        assert "help" in result.message.lower()
        assert "quit" in result.message.lower()


class TestHandleQuit:
    """Test suite for handle_quit command."""

    def test_handle_quit_returns_should_exit(self) -> None:
        """Test that quit returns should_exit=True."""
        store = TaskStore()

        result = handle_quit(store, [])

        assert result.should_exit is True
        assert "goodbye" in result.message.lower()


class TestDispatchCommand:
    """Test suite for dispatch_command function."""

    def test_dispatch_unknown_command(self) -> None:
        """Test dispatching unknown command."""
        store = TaskStore()

        result = dispatch_command(store, "unknown", [])

        assert result.success is False
        assert "unknown command" in result.message.lower()

    def test_dispatch_list_alias(self) -> None:
        """Test that 'ls' works as alias for 'list'."""
        store = TaskStore()

        result = dispatch_command(store, "ls", [])

        assert result.success is True

    def test_dispatch_delete_alias(self) -> None:
        """Test that 'rm' works as alias for 'delete'."""
        store = TaskStore()
        store.add("Task")

        result = dispatch_command(store, "rm", ["1"])

        assert result.success is True
        assert store.get(1) is None

    def test_dispatch_quit_aliases(self) -> None:
        """Test quit command aliases."""
        store = TaskStore()

        result = dispatch_command(store, "exit", [])
        assert result.should_exit is True

        result = dispatch_command(store, "q", [])
        assert result.should_exit is True

    def test_dispatch_complete_alias(self) -> None:
        """Test that 'complete' works as alias for 'done'."""
        store = TaskStore()
        store.add("Task")

        result = dispatch_command(store, "complete", ["1"])

        assert result.success is True
        assert store.get(1).completed is True

    def test_dispatch_incomplete_alias(self) -> None:
        """Test that 'incomplete' works as alias for 'undone'."""
        store = TaskStore()
        store.add("Task")
        store.mark_complete(1)

        result = dispatch_command(store, "incomplete", ["1"])

        assert result.success is True
        assert store.get(1).completed is False
