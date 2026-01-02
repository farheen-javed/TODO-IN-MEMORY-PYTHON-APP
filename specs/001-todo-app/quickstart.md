# Quickstart Guide: In-Memory Python Todo Console Application

## Prerequisites
- Python 3.13+ installed
- No external dependencies required (using standard library only)

## Setup
1. Clone the repository
2. Navigate to the project directory
3. Run the application: `python -m src.main`

## Running the Application
The application starts with a menu-driven interface:

```
=== Todo Console Application ===
1. Add Todo
2. View All Todos
3. View Pending Todos
4. View Completed Todos
5. Update Todo Status
6. Delete Todo
7. Exit
Choose an option:
```

## Basic Operations
1. **Add Todo**: Select option 1, enter title and optional description
2. **View Todos**: Select options 2, 3, or 4 to view all, pending, or completed todos
3. **Update Status**: Select option 5, enter todo ID to mark complete/incomplete
4. **Delete Todo**: Select option 6, enter todo ID to remove
5. **Exit**: Select option 7 to quit the application

## Data Flow
- All data is stored in-memory only
- Data is lost when the application terminates
- All operations are validated with user feedback