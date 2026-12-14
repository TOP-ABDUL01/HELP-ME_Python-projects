# To-Do List
# Features: Add tasks, View tasks, Remove tasks


def add_task(tasks):
    task = input("Enter task: ")
    tasks.append(task)
    print(f"Task '{task}' added successfully.") 

def view_tasks(tasks):
    if not tasks:
        print("No task avaliable to view.")
    else:
        print("\nTasks:")
        for index, task in enumerate(tasks, 1):
            print(f"{index}. {task.title()}")

def remove_task(tasks):
    user_input = input("Enter the task to be removed: ")
    if user_input not in tasks:
        print("Invalid option. Try again.")
    else:
        tasks.remove(user_input)
        print(f"Task '{user_input}' removed successfully")


def main():
    tasks = []

    while True:
        print("\nTo Do List.")
        print("1. Add task")
        print("2. View tasks")
        print("3. Remove task")
        print("0. Exit ")

        user_choice = input("Select your option: ")

        if user_choice == "1":
            add_task(tasks)
        elif user_choice == "2":
            view_tasks(tasks)
        elif user_choice == "3":
            remove_task(tasks)
        elif user_choice == "0":
            print("Thanks!")
            break
        else:
            print("Invalid option.")

        input("\nPress Enter to continue...")

if __name__ == "__main__":
    main()

