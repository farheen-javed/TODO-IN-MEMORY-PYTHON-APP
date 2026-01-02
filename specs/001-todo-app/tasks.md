# Tasks: In-Memory Python Todo Console Application (Hackathon – Phase I)

**Feature**: In-Memory Python Todo Console Application (Hackathon – Phase I)
**Branch**: 001-todo-app
**Created**: 2026-01-02
**Status**: Generated
**Input**: Feature specification and implementation plan from `/specs/001-todo-app/`

## Implementation Strategy

**MVP Approach**: Implement User Story 1 (Add Todo Items) first as the foundational capability, then incrementally add other features. The MVP will allow users to add new todo items with a unique ID, title, optional description, and initial pending status.

**Delivery Order**:
1. Phase 1: Project setup and foundational components
2. Phase 2: Core data model and service layer
3. Phase 3: User Story 1 - Add Todo Items (P1 priority)
4. Phase 4: User Story 2 - View and List Todo Items (P1 priority)
5. Phase 5: User Story 5 - Menu-Driven Navigation (P1 priority)
6. Phase 6: User Story 3 - Update and Mark Todo Items as Complete (P2 priority)
7. Phase 7: User Story 4 - Delete Todo Items (P2 priority)
8. Phase 8: Polish and cross-cutting concerns

## Dependencies

- **User Story 5 (Menu Navigation)**: Depends on User Stories 1-4 implementations
- **User Stories 2-4**: All depend on the foundational Todo model and service layer
- **User Stories 3-4**: Depend on User Story 1 for basic data creation

## Parallel Execution Examples

- **Per-Story Parallelism**: Within each user story phase, tasks that operate on different files can run in parallel (marked with [P])
- **Cross-Story Parallelism**: User Stories 2, 3, 4 can be developed in parallel after Story 1 and foundational components are complete

---

## Phase 1: Setup

**Goal**: Initialize project structure and basic configuration

- [ ] T001 Create project directory structure: src/models/, src/services/, src/cli/, src/lib/, tests/
- [ ] T002 Create basic README.md with project description
- [ ] T003 Create requirements.txt with Python version specification
- [ ] T004 Create main application entry point file src/cli/main.py

---

## Phase 2: Foundational Components

**Goal**: Implement core data model and service layer that will be used by all user stories

- [ ] T005 Create Todo class in src/models/todo.py with id, title, description, status attributes
- [ ] T006 Create TodoService class in src/services/todo_service.py with in-memory storage
- [ ] T007 Implement auto-incrementing ID generation in TodoService
- [ ] T008 [P] Create utility functions for input validation in src/lib/utils.py
- [ ] T009 [P] Implement error handling utilities in src/lib/utils.py

---

## Phase 3: User Story 1 - Add Todo Items (Priority: P1)

**Goal**: Enable users to add new todo items to their list

**Independent Test**: Can be fully tested by launching the application and successfully adding a new todo item with a title, optional description, and having it assigned a unique ID. The added todo should appear in the list of todos.

- [ ] T010 [US1] Implement add_todo method in TodoService with validation
- [ ] T011 [US1] Create CLI function to get todo input from user in src/cli/main.py
- [ ] T012 [US1] Implement menu option for adding todos in src/cli/main.py
- [ ] T013 [US1] Add validation for required title field
- [ ] T014 [US1] Test adding todo with title only
- [ ] T015 [US1] Test adding todo with title and description

---

## Phase 4: User Story 2 - View and List Todo Items (Priority: P1)

**Goal**: Enable users to view their todo items

**Independent Test**: Can be fully tested by adding one or more todos and then viewing them in different filter modes (all, completed, pending). The application should display the todos with their relevant information.

- [ ] T016 [US2] Implement get_all_todos method in TodoService
- [ ] T017 [US2] Implement get_todos_by_status method in TodoService
- [ ] T018 [US2] Create CLI function to display todos in src/cli/main.py
- [ ] T019 [US2] Implement menu option for viewing all todos in src/cli/main.py
- [ ] T020 [US2] Implement menu option for viewing pending todos in src/cli/main.py
- [ ] T021 [US2] Implement menu option for viewing completed todos in src/cli/main.py
- [ ] T022 [US2] Format output to show ID, title, description, and status
- [ ] T023 [US2] Test viewing all todos
- [ ] T024 [US2] Test viewing pending todos only
- [ ] T025 [US2] Test viewing completed todos only

---

## Phase 5: User Story 5 - Menu-Driven Navigation (Priority: P1)

**Goal**: Provide clear menu system for application navigation

**Independent Test**: Can be fully tested by navigating through all menu options and verifying each leads to the correct functionality.

- [ ] T026 [US5] Create main menu loop in src/cli/main.py
- [ ] T027 [US5] Implement menu display with options 1-7 (add, view all, view pending, view completed, update status, delete, exit)
- [ ] T028 [US5] Add input validation for menu selection
- [ ] T029 [US5] Implement error handling for invalid menu selections
- [ ] T030 [US5] Add clear visual formatting for menu interface
- [ ] T031 [US5] Test navigation between all menu options

---

## Phase 6: User Story 3 - Update and Mark Todo Items as Complete (Priority: P2)

**Goal**: Enable users to update their todo items and mark them as complete

**Independent Test**: Can be fully tested by selecting a todo and marking it as complete, then verifying it appears in the completed todos list.

- [ ] T032 [US3] Implement update_todo_status method in TodoService
- [ ] T033 [US3] Create CLI function to get todo ID for status update in src/cli/main.py
- [ ] T034 [US3] Implement menu option for updating todo status in src/cli/main.py
- [ ] T035 [US3] Add validation to ensure todo ID exists before updating
- [ ] T036 [US3] Implement toggle functionality (pending ↔ completed)
- [ ] T037 [US3] Test marking pending todo as complete
- [ ] T038 [US3] Test marking completed todo as pending

---

## Phase 7: User Story 4 - Delete Todo Items (Priority: P2)

**Goal**: Enable users to delete todo items

**Independent Test**: Can be fully tested by selecting a todo and deleting it, then verifying it no longer appears in any todo lists.

- [ ] T039 [US4] Implement delete_todo method in TodoService
- [ ] T040 [US4] Create CLI function to get todo ID for deletion in src/cli/main.py
- [ ] T041 [US4] Implement menu option for deleting todos in src/cli/main.py
- [ ] T042 [US4] Add validation to ensure todo ID exists before deletion
- [ ] T043 [US4] Add confirmation prompt before deletion (optional)
- [ ] T044 [US4] Test deleting existing todo
- [ ] T045 [US4] Test attempting to delete non-existent todo

---

## Phase 8: Polish & Cross-Cutting Concerns

**Goal**: Address edge cases, improve user experience, and ensure code quality

- [ ] T046 Handle edge case: what happens when a user tries to update/delete a non-existent todo ID
- [ ] T047 Handle edge case: how the system handles empty input for required fields like title
- [ ] T048 Handle edge case: what happens when there are no todos in the list for a specific status filter
- [ ] T049 Handle edge case: how the system handles very long text inputs for titles or descriptions
- [ ] T050 Ensure all code follows PEP 8 compliance standards
- [ ] T051 Add docstrings to all functions and classes
- [ ] T052 Implement graceful handling of application termination
- [ ] T053 Add meaningful error messages for all validation scenarios
- [ ] T054 Test end-to-end functionality of all 5 operations
- [ ] T055 Verify in-memory-only constraint is maintained (no file/database persistence)
- [ ] T056 Update README.md with usage instructions
- [ ] T057 Perform final integration test of all features