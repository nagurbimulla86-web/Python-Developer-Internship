
tasks = []

def show_tasks():
    print("\n===== MY TO-DO LIST =====")
    if not tasks:
        print("No tasks added yet!")
    else:
        for i, task in enumerate(tasks, 1):
            status = "Completed" if task["completed"] else "Pending"
            print(f"{i}. {task['name']} - {status}")

while True:
    print("\n1. Add Task")
    print("2. View Tasks")
    print("3. Complete Task")
    print("4. Delete Task")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter task name: ")
        tasks.append({"name": name, "completed": False})
        print("Task added successfully!")

    elif choice == "2":
        show_tasks()

    elif choice == "3":
        show_tasks()
        if tasks:
            try:
                n = int(input("Enter task number: "))
                if 1 <= n <= len(tasks):
                    tasks[n-1]["completed"] = True
                    print("Task completed!")
                else:
                    print("Invalid task number!")
            except ValueError:
                print("Enter a valid number!")

    elif choice == "4":
        show_tasks()
        if tasks:
            try:
                n = int(input("Enter task number: "))
                if 1 <= n <= len(tasks):
                    tasks.pop(n-1)
                    print("Task deleted!")
                else:
                    print("Invalid task number!")
            except ValueError:
                print("Enter a valid number!")

    elif choice == "5":
        print("Thank you!")
        break

    else:
        print("Invalid choice!")
