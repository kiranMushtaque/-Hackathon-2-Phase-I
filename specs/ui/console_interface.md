# Phase I UI Specifications - Console Interface

## Main Menu
```
==================================================
TASK MANAGEMENT SYSTEM - PHASE I
==================================================
1. Add Task
2. Delete Task
3. Update Task
4. View All Tasks
5. Mark Task as Complete
6. Mark Task as Incomplete
7. View Single Task
8. Exit
--------------------------------------------------
```

## Input Prompts
- Clear, descriptive prompts for each operation
- Input validation with immediate feedback
- Support for empty values where allowed
- Type conversion validation (e.g., numeric IDs)

### Add Task Flow
1. Prompt: "Enter task title: "
2. Validation: 1-255 characters
3. Prompt: "Enter task description (optional): "
4. Validation: 0-1000 characters
5. Success: Display created task with ID

### Delete Task Flow
1. Prompt: "Enter task ID to delete: "
2. Validation: Numeric ID, existing task
3. Success: Confirmation message
4. Error: Task not found message

### Update Task Flow
1. Prompt: "Enter task ID to update: "
2. Validation: Numeric ID, existing task
3. Display current task details
4. Prompt for new values (with option to keep current)
5. Validation: Apply same rules as Add Task
6. Success: Display updated task

### View Operations
- Consistent formatting across all view operations
- Tabular display for multiple items
- Detailed display for single items
- Status indicators (✓ for complete, ○ for incomplete)

## Display Formatting

### Single Task Display
```
ID: {task_id}
Title: {title}
Description: {description or '[No description]'}
Status: ✓ COMPLETE / ○ INCOMPLETE
Created: {YYYY-MM-DD HH:MM:SS}
Updated: {YYYY-MM-DD HH:MM:SS}
```

### Task List Display
```
Found {count} task(s):
  ID | Status | Title               | Description Preview
 --- | ------ | ------------------- | -------------------
  1  |   ✓    | Sample Task         | This is a sample...
  2  |   ○    | Another Task        | Another description
```

## Error Messages
- Clear, actionable error messages
- Distinguish between validation errors and system errors
- Suggest corrective actions where possible
- Maintain consistent error message format

## Navigation
- Menu-driven interface
- Clear option numbering
- Back to main menu after each operation
- Graceful exit option

## Accessibility
- High contrast formatting
- Clear separation between sections
- Descriptive labels
- Consistent interaction patterns