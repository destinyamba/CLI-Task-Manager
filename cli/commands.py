
"""Command-line interface commands for the task manager application."""
import json
import uuid
from datetime import timezone, datetime

DATA = "tasks.json"

def add_task():
    """Add a new task to the list."""
    _id = uuid.uuid4()
    title = input("Enter task title: ")
    description = input("Enter task description: ")
    priority = input("Enter task priority (low, medium, high): ")
    status = input("Enter task status (pending, in-progress, completed): ")
    due_date = input("Enter task due date(YYYY-MM-DD): ")
    created_at = datetime.now(timezone.utc)
    updated_at = datetime.now(timezone.utc)

    task = {
        "_id": str(_id),
        "title": title,
        "description": description,
        "priority": priority,
        "status": status,
        "due_date": due_date,
        "created_at": created_at.isoformat(),
        "updated_at": updated_at.isoformat()
    }

    try:
        with open(DATA, mode='r', encoding='utf-8') as f:
            data = f.read()
            tasks = json.loads(data) if data else []
    except FileNotFoundError:
        tasks = []

    tasks.append(task)

    with open(DATA, mode='w') as f:
        json.dump(tasks, f, indent=4)

    print(f"Task '{title}' added successfully. :::::: {_id}")

def list_tasks():
    """List all tasks."""
    with open(DATA, mode='r') as f:
        data = f.read()
        if not data:
            print('No tasks found.')
            return
    with open(DATA, mode="r") as f:
        tasks = json.load(f)
        json_str = json.dumps(tasks, indent=4)
        print(json_str)

def delete_task():
    """Delete a task by its ID."""
    _id = input('Enter task Id to delete: ')
    with open(DATA, mode="r") as f:
        tasks = json.load(f)
        tasks = [task for task in tasks if task["_id"] != _id]
    with open(DATA, mode="w") as f:
        json.dump(tasks, f, indent=4)

    print(f"Task '{_id}' deleted successfully.")