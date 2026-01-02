# In-Memory Python Todo Console Application

## Overview
This is a hackathon project for Phase I: An in-memory todo console application built with Python. The application provides basic CRUD functionality for managing todo items through a menu-driven interface, with all data stored in memory only (no persistence to files or databases).

## Features
- Add new todo items with unique IDs, titles, and optional descriptions
- View all todos or filter by status (pending/completed)
- Update todo status (mark as complete/incomplete)
- Delete todo items
- Menu-driven console interface

## Technology Stack
- Python 3.10+
- Standard library only (no external dependencies)
- Console-based interface

## Architecture
The application follows a clean architecture pattern with:
- Models: Data structures and business logic
- Services: Business operations and in-memory storage
- CLI: User interface and menu system
- Lib: Utility functions

## Phase II Migration
The code is structured to support easy migration to:
- FastAPI backend
- SQLModel persistence
- Web interface

## Usage
Run the application with Python:
```bash
python src/cli/main.py
```

## Constraints
- In-memory only (no file/database persistence)
- Console-only interface
- Single-user application
- Python standard library only