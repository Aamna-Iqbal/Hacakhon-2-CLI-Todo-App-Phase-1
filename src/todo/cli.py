"""CLI command handlers and utilities.

This module provides command parsing, dispatch, and handlers for all
CLI commands in the todo application.
"""

from dataclasses import dataclass
from typing import Callable

from todo.storage import TaskStore


@dataclass
class CommandResult:
    """Result of a CLI command execution.

    Attributes:
        success: Whether the command executed successfully.
        message: Message to display to the user.
        should_exit: Whether the application should exit after this command.
    """

    success: bool
    message: str
    should_exit: bool = False


def truncate(text: str, max_length: int = 30) -> str:
    """Truncate text to specified length with ellipsis.

    Args:
        text: The text to truncate.
        max_length: Maximum length including ellipsis (default 30).

    Returns:
        The text truncated with "..." suffix if longer than max_length,
        otherwise the original text.

    Example:
        >>> truncate("Short")
        'Short'
        >>> truncate("A" * 50, max_length=10)
        'AAAAAAA...'
    """
    if len(text) <= max_length:
        return text
    return text[: max_length - 3] + "..."


def parse_command(input_line: str) -> tuple[str, list[str]]:
    """Parse user input into command and arguments.

    Args:
        input_line: Raw user input from console.

    Returns:
        Tuple of (command_name, arguments_list).
        Command name is lowercased for case-insensitive matching.
        Arguments are stripped of whitespace.

    Example:
        >>> parse_command("ADD")
        ('add', [])
        >>> parse_command("delete 1")
        ('delete', ['1'])
        >>> parse_command("  LIST  ")
        ('list', [])
    """
    stripped = input_line.strip()
    if not stripped:
        return "", []

    parts = stripped.split()
    command = parts[0].lower()
    args = parts[1:] if len(parts) > 1 else []
    return command, args


def _parse_task_id(args: list[str]) -> tuple[int | None, str | None]:
    """Parse and validate task ID from arguments.

    Args:
        args: Command arguments list.

    Returns:
        Tuple of (task_id, error_message).
        If valid, returns (id, None).
        If invalid, returns (None, error_message).
    """
    if not args:
        return None, "Error: Task ID required. Usage: <command> <id>"

    try:
        task_id = int(args[0])
        if task_id <= 0:
            return None, "Error: Invalid ID. Please enter a positive number."
        return task_id, None
    except ValueError:
        return None, "Error: Invalid ID. Please enter a number."


def handle_add(store: TaskStore, args: list[str]) -> CommandResult:
    """Handle 'add' command - create a new task.

    Prompts user for title (required) and description (optional).

    Args:
        store: The TaskStore instance.
        args: Command arguments (unused for add).

    Returns:
        CommandResult indicating success or failure.
    """
    title = input("Title: ").strip()
    if not title:
        return CommandResult(
            success=False,
            message="Error: Title cannot be empty.",
        )

    description = input("Description: ").strip()
    task = store.add(title, description)

    return CommandResult(
        success=True,
        message=f'Task {task.id} created: "{task.title}"',
    )


def handle_list(store: TaskStore, args: list[str]) -> CommandResult:
    """Handle 'list' command - display all tasks.

    Args:
        store: The TaskStore instance.
        args: Command arguments (unused for list).

    Returns:
        CommandResult with formatted task list or empty message.
    """
    tasks = store.get_all()

    if not tasks:
        return CommandResult(
            success=True,
            message="No tasks found. Use 'add' to create a task.",
        )

    lines = []
    lines.append("ID | Status | Title                | Description")
    lines.append("---+--------+----------------------+--------------------------------")

    for task in tasks:
        status = "[x]" if task.completed else "[ ]"
        title = truncate(task.title, 20)
        desc = truncate(task.description, 30)
        lines.append(f"{task.id:>2} | {status}    | {title:<20} | {desc}")

    lines.append(f"\n{len(tasks)} task(s) total")

    return CommandResult(success=True, message="\n".join(lines))


def handle_done(store: TaskStore, args: list[str]) -> CommandResult:
    """Handle 'done' command - mark task as complete.

    Args:
        store: The TaskStore instance.
        args: Command arguments containing task ID.

    Returns:
        CommandResult indicating success or failure.
    """
    task_id, error = _parse_task_id(args)
    if error:
        return CommandResult(success=False, message=error)

    try:
        store.mark_complete(task_id)
        return CommandResult(
            success=True,
            message=f"Task {task_id} marked as complete.",
        )
    except KeyError:
        return CommandResult(
            success=False,
            message=f"Error: Task with ID {task_id} not found.",
        )


def handle_undone(store: TaskStore, args: list[str]) -> CommandResult:
    """Handle 'undone' command - mark task as incomplete.

    Args:
        store: The TaskStore instance.
        args: Command arguments containing task ID.

    Returns:
        CommandResult indicating success or failure.
    """
    task_id, error = _parse_task_id(args)
    if error:
        return CommandResult(success=False, message=error)

    try:
        store.mark_incomplete(task_id)
        return CommandResult(
            success=True,
            message=f"Task {task_id} marked as incomplete.",
        )
    except KeyError:
        return CommandResult(
            success=False,
            message=f"Error: Task with ID {task_id} not found.",
        )


def handle_update(store: TaskStore, args: list[str]) -> CommandResult:
    """Handle 'update' command - modify task title/description.

    Args:
        store: The TaskStore instance.
        args: Command arguments containing task ID.

    Returns:
        CommandResult indicating success or failure.
    """
    task_id, error = _parse_task_id(args)
    if error:
        return CommandResult(success=False, message=error)

    task = store.get(task_id)
    if task is None:
        return CommandResult(
            success=False,
            message=f"Error: Task with ID {task_id} not found.",
        )

    print(f"Current title: {task.title}")
    new_title = input("New title (Enter to keep): ").strip()

    print(f"Current description: {task.description}")
    new_desc = input("New description (Enter to keep): ").strip()

    # Only update fields that were provided
    title_to_set = new_title if new_title else None
    desc_to_set = new_desc if new_desc else None

    store.update(task_id, title=title_to_set, description=desc_to_set)

    return CommandResult(
        success=True,
        message=f"Task {task_id} updated.",
    )


def handle_delete(store: TaskStore, args: list[str]) -> CommandResult:
    """Handle 'delete' command - remove a task.

    Args:
        store: The TaskStore instance.
        args: Command arguments containing task ID.

    Returns:
        CommandResult indicating success or failure.
    """
    task_id, error = _parse_task_id(args)
    if error:
        return CommandResult(success=False, message=error)

    try:
        store.delete(task_id)
        return CommandResult(
            success=True,
            message=f"Task {task_id} deleted.",
        )
    except KeyError:
        return CommandResult(
            success=False,
            message=f"Error: Task with ID {task_id} not found.",
        )


def handle_help(store: TaskStore, args: list[str]) -> CommandResult:
    """Handle 'help' command - display available commands.

    Args:
        store: The TaskStore instance (unused).
        args: Command arguments (unused).

    Returns:
        CommandResult with help text.
    """
    help_text = """Available commands:
  add              - Add a new task
  list (ls)        - List all tasks
  update (edit)    - Update a task by ID
  delete (rm)      - Delete a task by ID
  done (complete)  - Mark task as complete
  undone (incomplete) - Mark task as incomplete
  help (?)         - Show this help message
  quit (exit, q)   - Exit the application"""

    return CommandResult(success=True, message=help_text)


def handle_quit(store: TaskStore, args: list[str]) -> CommandResult:
    """Handle 'quit' command - exit the application.

    Args:
        store: The TaskStore instance (unused).
        args: Command arguments (unused).

    Returns:
        CommandResult with should_exit=True.
    """
    return CommandResult(
        success=True,
        message="Goodbye!",
        should_exit=True,
    )


# Command handler type alias
CommandHandler = Callable[[TaskStore, list[str]], CommandResult]

# Command registry with aliases
COMMANDS: dict[str, CommandHandler] = {
    "add": handle_add,
    "list": handle_list,
    "ls": handle_list,
    "update": handle_update,
    "edit": handle_update,
    "delete": handle_delete,
    "rm": handle_delete,
    "remove": handle_delete,
    "done": handle_done,
    "complete": handle_done,
    "undone": handle_undone,
    "incomplete": handle_undone,
    "help": handle_help,
    "?": handle_help,
    "quit": handle_quit,
    "exit": handle_quit,
    "q": handle_quit,
}


def dispatch_command(
    store: TaskStore, command: str, args: list[str]
) -> CommandResult:
    """Dispatch a command to the appropriate handler.

    Args:
        store: The TaskStore instance.
        command: The command name (lowercase).
        args: Command arguments.

    Returns:
        CommandResult from the handler or error for unknown command.
    """
    handler = COMMANDS.get(command)
    if handler is None:
        return CommandResult(
            success=False,
            message="Unknown command. Type 'help' for available commands.",
        )
    return handler(store, args)
