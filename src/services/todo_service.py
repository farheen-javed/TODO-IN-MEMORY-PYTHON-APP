#!/usr/bin/env python3
"""
Todo Service

This module provides business logic and in-memory storage for todo items.
"""

from typing import List, Optional
from src.models.todo import Todo, TodoStatus


class TodoService:
    """Service class for managing todo items with in-memory storage."""

    def __init__(self):
        """Initialize the service with empty storage and ID counter."""
        self._todos: List[Todo] = []
        self._next_id = 1

    def _get_next_id(self) -> int:
        """Generate the next unique ID."""
        current_id = self._next_id
        self._next_id += 1
        return current_id

    def add_todo(self, title: str, description: Optional[str] = None) -> Todo:
        """
        Add a new todo item.

        Args:
            title: The title of the todo
            description: Optional description of the todo

        Returns:
            The created Todo object with a unique ID
        """
        if not title or not title.strip():
            raise ValueError("Title cannot be empty")

        todo_id = self._get_next_id()
        new_todo = Todo(
            id=todo_id,
            title=title.strip(),
            description=description.strip() if description else None,
            status=TodoStatus.PENDING
        )
        self._todos.append(new_todo)
        return new_todo

    def get_all_todos(self) -> List[Todo]:
        """Get all todos."""
        return self._todos.copy()

    def get_todos_by_status(self, status: TodoStatus) -> List[Todo]:
        """Get todos filtered by status."""
        return [todo for todo in self._todos if todo.status == status]

    def update_todo_status(self, todo_id: int, new_status: TodoStatus) -> bool:
        """
        Update the status of a todo.

        Args:
            todo_id: The ID of the todo to update
            new_status: The new status for the todo

        Returns:
            True if the todo was found and updated, False otherwise
        """
        for todo in self._todos:
            if todo.id == todo_id:
                todo.status = new_status
                return True
        return False

    def get_todo_status(self, todo_id: int) -> Optional[TodoStatus]:
        """
        Get the status of a specific todo.

        Args:
            todo_id: The ID of the todo

        Returns:
            The status of the todo if found, None otherwise
        """
        for todo in self._todos:
            if todo.id == todo_id:
                return todo.status
        return None

    def delete_todo(self, todo_id: int) -> bool:
        """
        Delete a todo by ID.

        Args:
            todo_id: The ID of the todo to delete

        Returns:
            True if the todo was found and deleted, False otherwise
        """
        for i, todo in enumerate(self._todos):
            if todo.id == todo_id:
                del self._todos[i]
                return True
        return False

    def get_todo_by_id(self, todo_id: int) -> Optional[Todo]:
        """
        Get a specific todo by ID.

        Args:
            todo_id: The ID of the todo

        Returns:
            The todo if found, None otherwise
        """
        for todo in self._todos:
            if todo.id == todo_id:
                return todo
        return None