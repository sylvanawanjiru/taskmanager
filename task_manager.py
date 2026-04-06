"""
Task Manager CLI - Python
Author: Sylvana Wanjiru
Date: 2026-04-01
Description: CLI application to manage tasks
"""

user = {
    "name": "User1",
    "tasks": []
}


def add_task():
    title = input("Enter task title: ")
    description = input("Enter description: ")
    due_date = input("Enter due date: ")

    task = {
        "id": len(user["tasks"]) + 1,  # unique ID
        "title": title,
        "description": description,
        "due_date": due_date,
        "status": "Pending"  # default status
    }

    user["tasks"].append(task)
    print("✅ Task added!")


def view_tasks():
    if not user["tasks"]:
        print("No tasks available.")
        return

    for task in user["tasks"]:
        print("\nID:", task["id"])
        print("Title:", task["title"])
        print("Description:", task["description"])
        print("Due Date:", task["due_date"])
        print("Status:", task["status"])


def view_task_by_id():
    task_id = int(input("Enter task ID: "))
    for task in user["tasks"]:
        if task["id"] == task_id:
            print("\nID:", task["id"])
            print("Title:", task["title"])
            print("Description:", task["description"])
            print("Due Date:", task["due_date"])
            print("Status:", task["status"])
            return
    print("Task not found.")


def update_task():
    task_id = int(input("Enter task ID to update: "))
    for task in user["tasks"]:
        if task["id"] == task_id:
            task["title"] = input("New title: ")
            task["description"] = input("New description: ")
            task["due_date"] = input("New due date: ")
            print("✅ Task updated!")
            return
    print("Task not found.")


def mark_complete():
    task_id = int(input("Enter task ID to mark complete: "))
    for task in user["tasks"]:
        if task["id"] == task_id:
            task["status"] = "Completed"
            print("✅ Task marked as completed!")
            return
    print("Task not found.")


def delete_task():
    task_id = int(input("Enter task ID to delete: "))
    for task in user["tasks"]:
        if task["id"] == task_id:
            user["tasks"].remove(task)
            print("🗑 Task deleted!")
            return
    print("Task not found.")


def delete_completed_tasks():
    user["tasks"] = [task for task in user["tasks"] if task["status"] != "Completed"]
    print("🧹 Completed tasks deleted!")


while True:
    print("\n--- TASK MANAGER ---")
    print("1. Add Task")
    print("2. View All Tasks")
    print("3. View Task by ID")
    print("4. Update Task")
    print("5. Mark Task Complete")
    print("6. Delete Task")
    print("7. Delete Completed Tasks")
    print("8. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_task()
    elif choice == "2":
        view_tasks()
    elif choice == "3":
        view_task_by_id()
    elif choice == "4":
        update_task()
    elif choice == "5":
        mark_complete()
    elif choice == "6":
        delete_task()
    elif choice == "7":
        delete_completed_tasks()
    elif choice == "8":
        print("Goodbye!")
        break
    else:
        print("Invalid choice. Please enter 1-8.")