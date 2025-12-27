# Phase I Database Specifications

## Data Model
Since Phase I uses in-memory storage, there is no traditional database. However, the data model remains consistent:

### Task Entity
```
{
  "task_id": Integer (auto-incrementing, primary key),
  "title": String (1-255 characters, required),
  "description": String (0-1000 characters, optional),
  "completed": Boolean (default: false),
  "created_at": ISO 8601 DateTime string,
  "updated_at": ISO 8601 DateTime string
}
```

## Storage Mechanism
- **Type**: Python dictionary (hash map)
- **Structure**: `{task_id: Task_object}`
- **Access Pattern**: Direct key-value lookup by task_id
- **Concurrency**: Single-threaded access (console application)
- **Lifetime**: Application runtime only

## Memory Management
- Tasks stored in memory as Task class instances
- Automatic cleanup when application terminates
- No explicit garbage collection required
- Memory usage scales linearly with task count

## Serialization
- Objects stored as native Python objects in memory
- For debugging/export: JSON serialization available through to_dict() method
- No permanent persistence layer

## Validation Layer
- Input validation occurs at the Task class level
- Prevents invalid data from entering storage
- Raises exceptions for invalid data