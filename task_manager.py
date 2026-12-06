"""
task_manager.py
This file saves the tasks in a CSV file and does all task operations:
add, view, update, delete and search.
"""

import csv
import os
from datetime import datetime

TASK_FILE = "tasks.csv"

# Every task is stored with these fields.
FIELDS = [
    "id",
    "name",
    "description",
    "category",
    "priority",
    "due_date",
    "status",
    "completed_date",
]


def load_tasks():
    """Read the tasks from the CSV file and return a list of dictionaries."""
    tasks = []

    if not os.path.exists(TASK_FILE):
        print("Task file not found. A new one will be created when you add a task.")
        return tasks

    try:
        with open(TASK_FILE, "r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for row in reader:
                task = {}
                for field in FIELDS:
                    task[field] = (row.get(field) or "").strip()

                # Skip records that do not have a valid ID or a task name.
                try:
                    int(task["id"])
                except ValueError:
                    print("Skipping an incorrect record in the task file.")
                    continue

                if task["name"] == "":
                    print("Skipping an incorrect record in the task file.")
                    continue

                tasks.append(task)
    except (OSError, csv.Error, UnicodeDecodeError) as error:
        print("Could not read the task file:", error)

    return tasks


def save_tasks(tasks):
    """Write the complete task list back to the CSV file."""
    try:
        with open(TASK_FILE, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=FIELDS, extrasaction="ignore")
            writer.writeheader()
            writer.writerows(tasks)
        return True
    except OSError as error:
        print("Could not save the task file:", error)
        return False


def ask_date(message, allow_blank=False):
    """Ask for a date and check that it is in DD-MM-YYYY format."""
    while True:
        value = input(message).strip()

        if allow_blank and value == "":
            return ""

        try:
            datetime.strptime(value, "%d-%m-%Y")
            return value
        except ValueError:
            print("Invalid date. Please use DD-MM-YYYY, for example 05-12-2026.")


def ask_priority(message, allow_blank=False):
    """Ask for a priority and accept only High, Medium or Low."""
    while True:
        value = input(message).strip()

        if allow_blank and value == "":
            return ""

        value = value.lower()

        if value == "high":
            return "High"
        if value == "medium":
            return "Medium"
        if value == "low":
            return "Low"

        print("Invalid priority. Please enter High, Medium or Low.")


def ask_status(message, allow_blank=False):
    """Ask for a status and accept only Pending, In Progress or Completed."""
    while True:
        value = input(message).strip()

        if allow_blank and value == "":
            return ""

        value = value.lower()

        if value == "pending":
            return "Pending"
        if value in ("in progress", "in-progress", "inprogress"):
            return "In Progress"
        if value in ("completed", "complete"):
            return "Completed"

        print("Invalid status. Please enter Pending, In Progress or Completed.")


def next_id(tasks):
    """Return the next task ID as a string."""
    highest = 0

    for task in tasks:
        try:
            number = int(task["id"])
            if number > highest:
                highest = number
        except (ValueError, KeyError):
            pass

    return str(highest + 1)


def find_task(tasks, task_id):
    """Find and return one task by its ID."""
    for task in tasks:
        if task["id"] == str(task_id):
            return task
    return None


def print_task_table(tasks):
    """Print tasks in a simple table."""
    print("-" * 92)
    print(f"{'ID':<5}{'Task':<30}{'Category':<12}{'Priority':<10}{'Due Date':<12}{'Status'}")
    print("-" * 92)

    for task in tasks:
        name = task["name"]
        if len(name) > 28:
            name = name[:25] + "..."

        print(
            f"{task['id']:<5}{name:<30}{task['category']:<12}"
            f"{task['priority']:<10}{task['due_date']:<12}{task['status']}"
        )

    print("-" * 92)


def add_task(tasks):
    """Take details from the user and add a new task."""
    print("\n--- Add New Task ---")

    name = input("Task name: ").strip()
    while name == "":
        print("Task name cannot be empty.")
        name = input("Task name: ").strip()

    description = input("Description: ").strip()

    category = input("Category (Academic/Personal/Project): ").strip()
    if category == "":
        category = "Other"

    priority = ask_priority("Priority (High/Medium/Low): ")
    due_date = ask_date("Due date (DD-MM-YYYY): ")
    status = ask_status("Status (Pending/In Progress/Completed): ")

    completed_date = ""
    if status == "Completed":
        completed_date = ask_date("Completion date (DD-MM-YYYY): ")

    task = {
        "id": next_id(tasks),
        "name": name,
        "description": description,
        "category": category,
        "priority": priority,
        "due_date": due_date,
        "status": status,
        "completed_date": completed_date,
    }

    tasks.append(task)
    save_tasks(tasks)
    print("Task added successfully. Task ID is", task["id"])


def view_tasks(tasks):
    """Show all tasks."""
    if len(tasks) == 0:
        print("\nNo tasks found. Please add a task first.")
        return

    print("\n--- All Tasks ---")
    print_task_table(tasks)


def update_task(tasks):
    """Update one task. Pressing Enter keeps the old value."""
    if len(tasks) == 0:
        print("\nNo tasks found. Please add a task first.")
        return

    task_id = input("Enter the ID of the task to update: ").strip()
    task = find_task(tasks, task_id)

    if task is None:
        print("Task not found.")
        return

    print("\nPress Enter to keep the old value.")

    name = input(f"Task name [{task['name']}]: ").strip()
    if name != "":
        task["name"] = name

    description = input(f"Description [{task['description']}]: ").strip()
    if description != "":
        task["description"] = description

    category = input(f"Category [{task['category']}]: ").strip()
    if category != "":
        task["category"] = category

    priority = ask_priority(f"Priority [{task['priority']}]: ", True)
    if priority != "":
        task["priority"] = priority

    due_date = ask_date(f"Due date [{task['due_date']}]: ", True)
    if due_date != "":
        task["due_date"] = due_date

    status = ask_status(f"Status [{task['status']}]: ", True)
    if status != "":
        task["status"] = status

        if status == "Completed" and task["completed_date"] == "":
            task["completed_date"] = ask_date("Completion date (DD-MM-YYYY): ")
        elif status != "Completed":
            task["completed_date"] = ""

    save_tasks(tasks)
    print("Task updated successfully.")


def delete_task(tasks):
    """Delete one task after asking for confirmation."""
    if len(tasks) == 0:
        print("\nNo tasks found. Please add a task first.")
        return

    task_id = input("Enter the ID of the task to delete: ").strip()
    task = find_task(tasks, task_id)

    if task is None:
        print("Task not found.")
        return

    print("Task:", task["name"])
    answer = input("Are you sure you want to delete this task? (y/n): ").strip().lower()

    if answer != "y":
        print("Delete cancelled.")
        return

    tasks.remove(task)
    save_tasks(tasks)
    print("Task deleted successfully.")


def search_task(tasks):
    """Search tasks by name, description or category."""
    keyword = input("Enter a task name or category to search: ").strip().lower()

    if keyword == "":
        print("Please enter something to search.")
        return

    found = []

    for task in tasks:
        if (
            keyword in task["name"].lower()
            or keyword in task["description"].lower()
            or keyword in task["category"].lower()
        ):
            found.append(task)

    if len(found) == 0:
        print("No matching tasks found.")
    else:
        print(f"\n--- Search Results ({len(found)}) ---")
        print_task_table(found)
