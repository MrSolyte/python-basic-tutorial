# Personal To-Do List Manager

tasks = []


def display_tasks():
    print("\n========== MY TASKS ==========")

    if not tasks:
        print("No tasks available.")
        return

    for index, task in enumerate(tasks, start=1):

        status = "Completed" if task["completed"] else "Pending"

        print(f"{index}. {task['name']} - {status}")

    print("==============================")


def add_task():
    task_name = input("\nEnter task name: ").strip()

    if not task_name:
        print("Task name cannot be empty.")
        return

    tasks.append({
        "name": task_name,
        "completed": False
    })

    print("Task added successfully.")


def complete_task():
    display_tasks()

    if not tasks:
        return

    try:
        choice = int(input("Enter task number to complete: "))

        if 1 <= choice <= len(tasks):
            tasks[choice - 1]["completed"] = True
            print("Task marked as completed.")

        else:
            print("Invalid task number.")

    except ValueError:
        print("Please enter a valid number.")


def delete_task():
    display_tasks()

    if not tasks:
        return

    try:
        choice = int(input("Enter task number to delete: "))

        if 1 <= choice <= len(tasks):
            removed = tasks.pop(choice - 1)
            print(f"Deleted task: {removed['name']}")

        else:
            print("Invalid task number.")

    except ValueError:
        print("Please enter a valid number.")


def main():

    while True:

        print("\n========== TO-DO MANAGER ==========")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Complete Task")
        print("4. Delete Task")
        print("5. Exit")

        choice = input("Select an option: ").strip()

        if choice == "1":
            add_task()

        elif choice == "2":
            display_tasks()

        elif choice == "3":
            complete_task()

        elif choice == "4":
            delete_task()

        elif choice == "5":
            print("Goodbye!")
            break

        else:
            print("Invalid option. Try again.")


if __name__ == "__main__":
    main()