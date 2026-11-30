tasks=[]
while True:

    print("==============================")
    print("       MY TO-DO LIST")
    print("==============================")

    print("1. Add Task")
    print("2. View Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Mark Completed")
    print("6. Mark Pending")
    print("7.Exit")

    choice = input("Enter your choice: ")

    print("Your choice is:", choice)
    if choice=="1":
        task=input("Enter your task :")
        tasks.append(task)
        print("Task added successfully")
    elif choice=="2":
        print("\nYour Tasks: ")
        for task in tasks:
            print("-",task)
    elif choice=="3":
        for i,task in enumerate(tasks):
            print(i+1,task)
        n=int(input("Enter task number to update: "))
        if 1<=n<=len(tasks):
            new_task=input("Enter new task: ")
            tasks[n-1]=new_task
            print("Task updated successfully")
        else:
            print("Invalid task number!")
    elif choice == "4":
        for i, task in enumerate(tasks):
            print(i + 1, task)
        n = int(input("Enter task number to delete: "))
        if 1<=n<=len(tasks):
            tasks.pop(n - 1)
            print("Task deleted successfully!")
        else:
            print("Invalid task number!")
    elif choice == "5":
        for i, task in enumerate(tasks):
            print(i + 1, task)
        n = int(input("Enter task number to complete: "))
        if 1<=n<=len(tasks):
            if not tasks[n-1].startswith("✓"):
                tasks[n - 1] = "✓ " + tasks[n - 1]
                print("Task marked as completed!")
            else:
                print("Task is already completed")
        else:
            print("Invalid task number!")
    elif choice == "6":
        for i, task in enumerate(tasks):
            print(i + 1, task)
        n = int(input("Enter task number to mark pending: "))
        if 1 <= n <= len(tasks):
            if tasks[n-1].startswith("✓ "):
                tasks[n-1] = tasks[n-1][2:]
                print("Task marked as pending!")
            else:
                print("Task is already pending!")
        else:
            print("Invalid task number!")
    elif choice == "7":
        print("Thank you for using My To-Do List!")
        break
    else:
        print("Invalid choice please select 1 to 7")
    
