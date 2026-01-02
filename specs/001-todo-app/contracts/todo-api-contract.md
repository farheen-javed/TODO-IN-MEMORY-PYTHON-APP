# API Contract: Todo Console Application

## Overview
This document outlines the planned API endpoints for the todo application, designed for future migration to FastAPI with database persistence.

## Data Models

### Todo
```json
{
  "id": 1,
  "title": "string",
  "description": "string (optional)",
  "status": "pending|completed"
}
```

## Endpoints

### Create Todo
- **POST** `/todos`
- Request: `{ "title": "string", "description": "string (optional)" }`
- Response: `201 Created` with the created Todo object
- Validation: Title is required and must not be empty

### Get All Todos
- **GET** `/todos`
- Response: `200 OK` with array of Todo objects
- Query params: `status` (optional, "pending" or "completed")

### Get Todo by ID
- **GET** `/todos/{id}`
- Response: `200 OK` with Todo object or `404 Not Found`

### Update Todo
- **PUT** `/todos/{id}`
- Request: `{ "title": "string", "description": "string", "status": "pending|completed" }`
- Response: `200 OK` with updated Todo object or `404 Not Found`

### Delete Todo
- **DELETE** `/todos/{id}`
- Response: `204 No Content` or `404 Not Found`