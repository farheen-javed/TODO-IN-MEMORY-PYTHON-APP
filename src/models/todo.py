#!/usr/bin/env python3
"""
Todo Model

This module defines the Todo data structure and status enum.
"""

from enum import Enum
from dataclasses import dataclass
from typing import Optional


class TodoStatus(Enum):
    """Enum for todo status."""
    PENDING = "pending"
    COMPLETED = "completed"


@dataclass
class Todo:
    """Represents a todo item with id, title, description, and status."""

    id: int
    title: str
    description: Optional[str] = None
    status: TodoStatus = TodoStatus.PENDING

    def __post_init__(self):
        """Validate the todo after initialization."""
        if not self.title:
            raise ValueError("Title cannot be empty")
        if not isinstance(self.id, int) or self.id <= 0:
            raise ValueError("ID must be a positive integer")