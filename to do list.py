def show_tasks(tasks):
    if len(tasks) == 0:
        print("\nNo tasks available.\n")
    else:
        print("\n===== Your Tasks =====")
        for i in range(len(tasks)):
            print(f"{i + 1}. {tasks[i]}")
        print()


tasks = []

while True:
    print("===== TO-DO LIST =====")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Remove Task")
    print("4. Exit")

    choice = input("Enter your choice (1-4): ")

    if choice == "1":
        task = input("Enter a new task: ")
        tasks.append(task)
        print("Task added successfully!\n")

    elif choice == "2":
        show_tasks(tasks)

    elif choice == "3":
        show_tasks(tasks)

        if len(tasks) > 0:
            task_number = int(input("Enter task number to remove: "))

            if 1 <= task_number <= len(tasks):
                removed_task = tasks.pop(task_number - 1)
                print(f"'{removed_task}' removed successfully!\n")
            else:
                print("Invalid task number.\n")

    elif choice == "4":
        print("Thank you for using To-Do List!")
        break

    else:
        print("Invalid choice! Please try again.\n")