


#!/usr/bin/env python3
from colorama import Fore, Style, init
from datetime import datetime

init(autoreset=True)


class Task:
    def __init__(self, task_id: int, title: str, description: str = ""):
        self.id = task_id
        self.title = title
        self.description = description
        self.completed = False
        self.created_at = datetime.now()
        self.updated_at = datetime.now()

    def mark_complete(self):
        self.completed = True
        self.updated_at = datetime.now()

    def mark_incomplete(self):
        self.completed = False
        self.updated_at = datetime.now()


class TaskManager:
    def __init__(self):
        self.tasks = {}
        self.counter = 1

    def add_task(self, title, description=""):
        task = Task(self.counter, title, description)
        self.tasks[self.counter] = task
        self.counter += 1
        return task

    def delete_task(self, task_id):
        return self.tasks.pop(task_id, None)

    def get_task(self, task_id):
        return self.tasks.get(task_id)

    def list_tasks(self):
        return list(self.tasks.values())


# ---------------- UI HELPERS ---------------- #

def header(title):
    print(Fore.CYAN + "=" * 60)
    print(Fore.CYAN + title.center(60))
    print(Fore.CYAN + "=" * 60)


def success(msg):
    print(Fore.GREEN + "✔ " + msg)


def error(msg):
    print(Fore.RED + "✖ " + msg)


def info(msg):
    print(Fore.YELLOW + msg)


def show_task(task):
    status = Fore.GREEN + "COMPLETED" if task.completed else Fore.YELLOW + "PENDING"
    print(Fore.CYAN + "-" * 60)
    print(f"ID        : {task.id}")
    print(f"Title     : {task.title}")
    print(f"Desc      : {task.description or 'N/A'}")
    print(f"Status    : {status}")
    print(f"Created   : {task.created_at.strftime('%Y-%m-%d %H:%M')}")
    print(Fore.CYAN + "-" * 60)


def menu():
    header("TASK MANAGEMENT SYSTEM - PHASE I")
    print(Fore.YELLOW + "1. Add Task")
    print(Fore.YELLOW + "2. View All Tasks")
    print(Fore.YELLOW + "3. Update Task")
    print(Fore.YELLOW + "4. Delete Task")
    print(Fore.YELLOW + "5. Mark Task Complete")
    print(Fore.YELLOW + "6. Exit")
    print(Fore.CYAN + "-" * 60)


def main():
    manager = TaskManager()

    while True:
        menu()
        choice = input("Select option (1-6): ").strip()

        if choice == "1":
            title = input("Enter title: ").strip()
            if not title:
                error("Title cannot be empty")
                continue
            desc = input("Enter description: ").strip()
            task = manager.add_task(title, desc)
            success(f"Task added with ID {task.id}")

        elif choice == "2":
            tasks = manager.list_tasks()
            if not tasks:
                info("No tasks found.")
            for t in tasks:
                show_task(t)

        elif choice == "3":
            try:
                tid = int(input("Enter task ID: "))
                task = manager.get_task(tid)
                if not task:
                    error("Task not found")
                    continue
                title = input("New title (leave blank to keep): ")
                desc = input("New description (leave blank to keep): ")
                if title:
                    task.title = title
                if desc:
                    task.description = desc
                success("Task updated successfully")
            except ValueError:
                error("Invalid ID")

        elif choice == "4":
            try:
                tid = int(input("Task ID to delete: "))
                if manager.delete_task(tid):
                    success("Task deleted")
                else:
                    error("Task not found")
            except ValueError:
                error("Invalid input")

        elif choice == "5":
            try:
                tid = int(input("Task ID: "))
                task = manager.get_task(tid)
                if task:
                    task.mark_complete()
                    success("Task marked complete")
                else:
                    error("Task not found")
            except ValueError:
                error("Invalid input")

        elif choice == "6":
            print(Fore.CYAN + "\nThank you for using Task Manager 👋")
            break

        else:
            error("Invalid option!")


if __name__ == "__main__":
    main()
