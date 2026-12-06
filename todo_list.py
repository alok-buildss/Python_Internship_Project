
import json
import os

FILE_NAME = "tasks.json"


def load_tasks():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return []


def save_tasks(tasks):
    with open(FILE_NAME, "w") as file:
        json.dump(tasks, file, indent=4)


def add_task(tasks):
    task_name = input("Enter your task: ")

    task = {
        "id": len(tasks) + 1,
        "task": task_name
    }

    tasks.append(task)
    save_tasks(tasks)

    print("Task added successfully!")


def view_tasks(tasks):
    print("\n===== YOUR TASKS =====")

    if not tasks:
        print("No tasks available.")
    else:
        for task in tasks:
            print(task["id"], task["task"])


def main():
    my_tasks = load_tasks()

    while True:
        print("\n===== TO-DO LIST =====")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_task(my_tasks)

        elif choice == "2":
            view_tasks(my_tasks)

        elif choice == "3":
            print("Thank you for using To-Do List!")
            break

        else:
            print("Invalid choice! Try again.")


if __name__ == "__main__":
    main()
