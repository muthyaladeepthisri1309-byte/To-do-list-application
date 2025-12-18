# To-Do List Application (Command Line)

tasks = []

def show_menu():
    print("\n--- TO-DO LIST MENU ---")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Mark Task as Completed")
    print("6. Exit")

def add_task():
    task = input("Enter the task: ")
    tasks.append({"task": task, "status": "Pending"})
    print("Task added!")

def view_tasks():
    if len(tasks) == 0:
        print("No tasks available.")
    else:
        for i in range(len(tasks)):
            print(f"{i+1}. {tasks[i]['task']} - {tasks[i]['status']}")

def update_task():
    view_tasks()
    num = int(input("Enter task number to update: "))
    if 1 <= num <= len(tasks):
        new_task = input("Enter new task: ")
        tasks[num-1]["task"] = new_task
        print("Task updated!")
    else:
        print("Invalid task number")

def delete_task():
    view_tasks()
    num = int(input("Enter task number to delete: "))
    if 1 <= num <= len(tasks):
        tasks.pop(num-1)
        print("Task deleted!")
    else:
        print("Invalid task number")

def complete_task():
    view_tasks()
    num = int(input("Enter task number to complete: "))
    if 1 <= num <= len(tasks):
        tasks[num-1]["status"] = "Completed"
        print("Task marked as completed!")
    else:
        print("Invalid task number")

while True:
    show_menu()
    choice = input("Enter choice (1-6): ")

    if choice == "1":
        add_task()
    elif choice == "2":
        view_tasks()
    elif choice == "3":
        update_task()
    elif choice == "4":
        delete_task()
    elif choice == "5":
        complete_task()
    elif choice == "6":
        print("Goodbye!")
        break
    else:
        print("Invalid choice")

