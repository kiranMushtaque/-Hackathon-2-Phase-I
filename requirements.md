# Phase I Requirements - Console Task Manager

# Project Overview
This project implements a spec-driven task management system with two phases:
- Phase I: Python console application with in-memory storage
- Phase II: Authenticated API with Better Auth integration

# Phase I Requirements
- Technology Stack: Python 3.13+, UV package manager, Claude Code + Spec-Kit Plus
- In-memory console application
- 5 Basic Features: Add Task, Delete Task, Update Task, View Task List, Mark as Complete/Incomplete
- All code in `/src/` folder
- Validation: Title (1-255 chars), Description (max 1000 chars), Completed (boolean)

# Basic Features Required:
1. Add Task - Create new tasks with title and optional description
2. Delete Task - Remove tasks by ID
3. Update Task - Modify existing task properties
4. View Task List - Display all tasks with status
5. Mark as Complete/Incomplete - Toggle task completion status

# Validation Rules:
- Title: 1-255 characters, required
- Description: 0-1000 characters, optional
- Completed: boolean value (true/false)
- Task ID: auto-generated integer, unique

# Technical Requirements:
- In-memory storage using Python dictionaries
- Type hints for all functions
- Comprehensive error handling
- Input validation
- User-friendly console interface