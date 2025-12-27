# Phase I - Console Task Manager

A spec-driven task management system implemented as a Python console application with in-memory storage.

## Overview
Phase I implements a console-based task management system that provides basic CRUD operations for managing personal tasks. The system follows spec-driven development principles and includes comprehensive validation.

## Features
1. **Add Task** - Create new tasks with title and optional description
2. **Delete Task** - Remove tasks by ID
3. **Update Task** - Modify existing task properties
4. **View Task List** - Display all tasks with status
5. **Mark as Complete/Incomplete** - Toggle task completion status

## Requirements
- Python 3.13+
- No external dependencies (pure Python standard library)

## Installation & Usage
1. Navigate to the `phase1/src/` directory
2. Run the application: `python main.py`
3. Follow the on-screen menu prompts

## Validation Rules
- Title: 1-255 characters, required
- Description: 0-1000 characters, optional
- Completed: boolean value (true/false)
- Task ID: auto-generated integer, unique

## Architecture
- **Data Model**: Task class with validation
- **Storage**: In-memory dictionary (Python dict)
- **Interface**: Console-based menu system
- **Validation**: Performed at the model level

## File Structure
```
phase1/
├── src/                    # Source code
│   └── main.py             # Main application
├── specs/                  # Specifications
│   ├── overview.md         # Overall specs
│   ├── features/           # Feature specs
│   │   └── task_management.md
│   ├── database/           # Data model specs
│   │   └── model.md
│   └── ui/                 # UI specs
│       └── console_interface.md
├── constitution.md         # Project principles
├── requirements.md         # Requirements doc
└── README.md               # This file
```

## Design Principles
- Security First: Input validation at every level
- User Privacy: Local data only (no network transmission)
- Scalability: Efficient in-memory operations
- Maintainability: Clean, well-documented code
- Spec Compliance: Strict adherence to defined specs

## Limitations
- Data is stored in memory only (lost on application exit)
- Single-user, local-only operation
- No persistent storage