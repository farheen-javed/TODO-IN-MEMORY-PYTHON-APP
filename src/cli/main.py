#!/usr/bin/env python3
"""
Main entry point for the In-Memory Python Todo Console Application.

This application provides a menu-driven interface for managing todo items
with in-memory storage only.
"""

import sys
import os
# Add the project root to the path so we can import from other directories
project_root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
if project_root not in sys.path:
    sys.path.append(project_root)

from src.cli.todo_cli import TodoCLI


def main():
    """Main entry point for the application."""
    cli = TodoCLI()
    cli.run()


if __name__ == "__main__":
    main()