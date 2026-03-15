tasks = []

while True:
    print("\n1. Show tasks")
    print("2. Add task")
    print("3. Remove task")
    print("4. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        print("\nTasks:")
        for task in tasks:
            print("-", task)

    elif choice == "2":
        new_task = input("Enter new task: ")
        tasks.append(new_task)

    elif choice == "3":
        remove_task = input("Enter task to remove: ")
        if remove_task in tasks:
            tasks.remove(remove_task)

    elif choice == "4":
        break
