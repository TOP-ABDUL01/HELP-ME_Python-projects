# To-Do List
# Features: Add tasks, View tasks, Remove tasks

"""
Let me put this right here.
So after writing the program finish, i decided to feed🙄 it to AI
for review and it was really interesting, because this is the first 
time writing a program and reviewing it with AI. 
It fixed some bugs and also like improved my thinking with writing 
a better code like 'removed neccessary else statements.

AI review snippets: 
"Your code is clean, easy to follow, and uses good 
foundational practices like breaking logic into separate 
functions and using an if __name__ == "__main__": guard."

"""

def add_task(tasks):
    task = input("Enter task: ").strip()
    if not task: # AI
        print("Task cannot be empty.")
    # AI, removed the else statement
        return
    tasks.append(task)
    print(f"Task '{task}' added successfully.")

def view_tasks(tasks):
    if not tasks:
        print("No task avaliable to view.")
        return
    print("\nTasks:")
    for index, task in enumerate(tasks, 1):
        print(f"{index}. {task.title()}")

# AI, on the whole remove_task function, i was trying to remove the task using the index 
# just could not figure it out then
def remove_task(tasks):
    if not tasks:
        print("No tasks available to remove.")
        return

    view_tasks(tasks)
    try:
        task_num = int(input("\nEnter the task number to remove: "))
        if 1 <= task_num <= len(tasks):
            removed = tasks.pop(task_num - 1)
            print(f"Task '{removed} removed successfully.")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Please enter a valid number.")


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

    
