#!/usr/bin/env python3
"""
Utility Functions

This module provides utility functions for input validation and error handling.
"""

def validate_title(title: str) -> bool:
    """
    Validate that a title is not empty.

    Args:
        title: The title to validate

    Returns:
        True if valid, False otherwise
    """
    return bool(title and title.strip())


def validate_todo_id(todo_id: int) -> bool:
    """
    Validate that a todo ID is a positive integer.

    Args:
        todo_id: The ID to validate

    Returns:
        True if valid, False otherwise
    """
    return isinstance(todo_id, int) and todo_id > 0