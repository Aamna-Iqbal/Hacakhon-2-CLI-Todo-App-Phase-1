"""Main entry point for the todo application.

This module provides the main() function that runs the interactive
console loop for the todo application.
"""

from todo.storage import TaskStore
from todo.cli import parse_command, dispatch_command


WELCOME_MESSAGE = """
=====================================
  Todo App - Phase I
=====================================
Type 'help' for available commands.
"""


def main() -> None:
    """Run the todo application main loop.

    Initializes the task store and runs an interactive REPL that
    accepts user commands until 'quit' or 'exit' is entered.

    The main loop:
    1. Displays a welcome message on startup
    2. Prompts for user input with 'todo> '
    3. Parses and dispatches commands
    4. Displays results
    5. Exits gracefully on quit command or Ctrl+C

    Example:
        $ python -m todo.main
        =====================================
          Todo App - Phase I
        =====================================
        Type 'help' for available commands.

        todo> add
        Title: Buy groceries
        Description: Milk, eggs
        Task 1 created: "Buy groceries"

        todo> quit
        Goodbye!
    """
    store = TaskStore()
    print(WELCOME_MESSAGE)

    while True:
        try:
            user_input = input("todo> ")
            command, args = parse_command(user_input)

            if not command:
                # Empty input, just show prompt again
                continue

            result = dispatch_command(store, command, args)
            print(result.message)

            if result.should_exit:
                break

        except KeyboardInterrupt:
            print("\nGoodbye!")
            break
        except EOFError:
            print("\nGoodbye!")
            break


if __name__ == "__main__":
    main()
