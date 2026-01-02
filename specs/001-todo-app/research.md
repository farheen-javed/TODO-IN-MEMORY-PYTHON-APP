# Research: In-Memory Python Todo Console Application (Hackathon – Phase I)

## Decision: Data Structure Choice
**Rationale**: For the in-memory storage of todo items, we'll use a Python list of dictionaries. This approach provides O(1) append operations for adding new todos and allows for easy iteration when filtering by status. While a dictionary with ID as key would provide O(1) lookup by ID, the list approach is simpler for this console application and allows natural ordering.

**Alternatives considered**:
- Dictionary with ID as key: Better for lookups but more complex for status filtering
- Class-based approach with a list: More object-oriented but potentially over-engineered for this use case
- Named tuples: Immutable, but would require recreation for updates

## Decision: Todo ID Strategy
**Rationale**: We'll use auto-incrementing integer IDs starting from 1. This provides a simple, predictable way to identify todos. The ID will be assigned when a new todo is created, using the length of the current todo list + 1 to ensure uniqueness. This approach is simple and works well for in-memory storage.

**Alternatives considered**:
- UUIDs: More complex and unnecessary for this in-memory application
- Timestamp-based IDs: Could potentially have collisions and are harder to reference
- User-provided IDs: Would complicate validation and could lead to duplicates

## Decision: Model / Service / CLI Separation
**Rationale**: We'll implement a clear separation of concerns:
- `models/`: Contains the Todo class definition and any data-related logic
- `services/`: Contains business logic for todo operations (add, update, delete, filter)
- `cli/`: Contains the user interface logic and command parsing

This separation makes the code modular, testable, and maintainable, aligning with the constitution's principle of maintainability.

**Alternatives considered**:
- Monolithic approach: Would violate separation of concerns
- More complex layering: Would be over-engineered for this simple application

## Decision: Input Validation and Error Handling
**Rationale**: We'll implement comprehensive input validation at the CLI layer and provide clear, user-friendly error messages. This includes checking for empty titles when adding todos, validating todo IDs exist before operations, and handling invalid menu selections. This approach ensures robust error handling as required by the constitution.

**Alternatives considered**:
- Minimal validation: Would not meet the error handling requirements
- Complex validation framework: Would be over-engineering for this simple application

## Decision: Phase II (FastAPI + DB) Compatibility
**Rationale**: We'll structure the code to make migration to FastAPI + database as straightforward as possible by:
1. Using clear service layer abstractions that can later interface with a database
2. Creating DTO-like structures that can easily map to API responses
3. Keeping business logic separate from CLI interface
4. Using consistent naming that can map to API endpoints

This approach ensures extensibility as required by the constitution.

**Alternatives considered**:
- Direct implementation without future considerations: Would violate the extensibility principle
- Over-engineering with full API interfaces: Would be premature and violate simplicity principle