tasks = []

def add_task():
    task = input("Enter a task: ")
    tasks.append(task)
    print(f"Task '{task}' successfully added..")

def list_tasks():
    if not tasks:
        print("There are no tasks currently..")
    else:
        print("Current tasks: ")
        for index, task in enumerate(tasks):
            print(f"Task #{index}. {task}")
        
def delete_task():
    list_tasks()
    try:
        task_to_delete = int(input("Choose the # of the task you want to delete: "))
        if task_to_delete >= 0 and task_to_delete < len(tasks):
            tasks.pop(task_to_delete)
            print(f"Task {task_to_delete} has been removed..")


        else:
            print(f"Task #{task_to_delete} was not found..")
    except:
        print("Invalid input")

if __name__ == "__main__":
    print("Welcome to the TO DO LIST APP")

    while True:
        print("\n")
        print("Please select one of the following: ")
        print("------------------------------------")
        print("1. Add a new task")
        print("2. Delete a task")
        print("3. List tasks")
        print("4. Quit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_task()
        elif choice == "2":
            delete_task()
        elif choice == "3":
            list_tasks()
        elif choice == "4":
            break
        else:
            print("Please give a valid input..")

