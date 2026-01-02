#!/usr/bin/env python3
"""
Todo Console Interface

This module provides the CLI interface for the todo application.
"""

import sys
import os
# Add the project root to the path so we can import from other directories
project_root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
if project_root not in sys.path:
    sys.path.append(project_root)

from src.services.todo_service import TodoService
from src.models.todo import Todo, TodoStatus


class TodoCLI:
    """Main CLI interface for the todo application."""

    def __init__(self):
        """Initialize the CLI with a todo service."""
        self.todo_service = TodoService()

    def display_menu(self):
        """Display the main menu options."""
        print("\n" + "="*50)
        print("           TODO APPLICATION MENU")
        print("="*50)
        print("1. Add a new todo")
        print("2. View all todos")
        print("3. View pending todos")
        print("4. View completed todos")
        print("5. Update todo status")
        print("6. Delete a todo")
        print("7. Exit")
        print("-"*50)

    def get_user_choice(self):
        """Get and validate user menu choice."""
        try:
            choice = input("Please select an option (1-7): ").strip()
            if choice in ["1", "2", "3", "4", "5", "6", "7"]:
                return choice
            else:
                print("Invalid choice. Please select a number between 1 and 7.")
                return None
        except KeyboardInterrupt:
            print("\nExiting application...")
            return "7"

    def add_todo(self):
        """Add a new todo item."""
        print("\n--- Add New Todo ---")
        title = input("Enter todo title: ").strip()

        if not title:
            print("Error: Title cannot be empty.")
            return

        description = input("Enter optional description (press Enter to skip): ").strip()
        if not description:
            description = None

        todo = self.todo_service.add_todo(title, description)
        print(f"Successfully added todo with ID: {todo.id}")

    def view_todos(self, status_filter=None):
        """View todos with optional status filter."""
        if status_filter == "pending":
            todos = self.todo_service.get_todos_by_status(TodoStatus.PENDING)
            title = "Pending Todos"
        elif status_filter == "completed":
            todos = self.todo_service.get_todos_by_status(TodoStatus.COMPLETED)
            title = "Completed Todos"
        else:
            todos = self.todo_service.get_all_todos()
            title = "All Todos"

        print(f"\n--- {title} ---")
        if not todos:
            print("No todos found.")
            return

        for todo in todos:
            status_str = "✓" if todo.status == TodoStatus.COMPLETED else "○"
            description_str = f" - {todo.description}" if todo.description else ""
            print(f"{status_str} [{todo.id}] {todo.title}{description_str}")

    def update_todo_status(self):
        """Update the status of a todo."""
        print("\n--- Update Todo Status ---")
        try:
            todo_id = int(input("Enter the ID of the todo to update: ").strip())
        except ValueError:
            print("Error: Please enter a valid integer ID.")
            return

        # Check if todo exists
        all_todos = self.todo_service.get_all_todos()
        todo_exists = any(todo.id == todo_id for todo in all_todos)

        if not todo_exists:
            print(f"Error: No todo found with ID {todo_id}.")
            return

        # Toggle the status
        current_status = self.todo_service.get_todo_status(todo_id)
        if current_status == TodoStatus.PENDING:
            new_status = TodoStatus.COMPLETED
        else:
            new_status = TodoStatus.PENDING

        self.todo_service.update_todo_status(todo_id, new_status)
        print(f"Todo ID {todo_id} status updated to {'completed' if new_status == TodoStatus.COMPLETED else 'pending'}.")

    def delete_todo(self):
        """Delete a todo."""
        print("\n--- Delete Todo ---")
        try:
            todo_id = int(input("Enter the ID of the todo to delete: ").strip())
        except ValueError:
            print("Error: Please enter a valid integer ID.")
            return

        # Check if todo exists
        all_todos = self.todo_service.get_all_todos()
        todo_exists = any(todo.id == todo_id for todo in all_todos)

        if not todo_exists:
            print(f"Error: No todo found with ID {todo_id}.")
            return

        self.todo_service.delete_todo(todo_id)
        print(f"Todo ID {todo_id} deleted successfully.")

    def run(self):
        """Main application loop."""
        print("Welcome to the Todo Application!")
        print("This application stores all data in memory only.")
        print("Data will be lost when the application exits.")

        while True:
            self.display_menu()
            choice = self.get_user_choice()

            if choice == "1":
                self.add_todo()
            elif choice == "2":
                self.view_todos()
            elif choice == "3":
                self.view_todos("pending")
            elif choice == "4":
                self.view_todos("completed")
            elif choice == "5":
                self.update_todo_status()
            elif choice == "6":
                self.delete_todo()
            elif choice == "7":
                print("\nThank you for using the Todo Application!")
                print("Goodbye!")
                break

            # Pause to let user see the result before showing menu again
            input("\nPress Enter to continue...")