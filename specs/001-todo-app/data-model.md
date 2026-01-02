# Data Model: In-Memory Python Todo Console Application (Hackathon – Phase I)

## Todo Entity

### Attributes
- **id**: Integer, unique identifier for the todo item
  - Auto-incrementing, starting from 1
  - Required field, immutable after creation
- **title**: String, the main description of the todo
  - Required field, minimum 1 character
  - Cannot be empty or only whitespace
- **description**: String, optional additional details
  - Optional field, can be empty
  - Default: empty string if not provided
- **status**: String, indicates completion state
  - Enum: "pending" or "completed"
  - Default: "pending" when created

### State Transitions
- **pending** → **completed**: When user marks todo as complete
- **completed** → **pending**: When user marks todo as incomplete

### Validation Rules
- ID must be unique within the application session
- Title must not be empty (after trimming whitespace)
- Status must be either "pending" or "completed"
- ID must exist when performing update/delete operations

## TodoList Collection

### Structure
- A Python list containing Todo entities
- Maintains order of creation (FIFO)
- Provides methods for filtering by status

### Operations
- **Add**: Append new Todo to the list
- **Find by ID**: Search list for Todo with specific ID
- **Filter by status**: Return subset of Todos matching status
- **Update**: Modify existing Todo's attributes
- **Delete**: Remove Todo from the list

### Constraints
- All operations are in-memory only
- Data is lost when application terminates
- No duplicate IDs allowed