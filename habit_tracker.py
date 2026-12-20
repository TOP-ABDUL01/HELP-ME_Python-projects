# Habit Tracker
# Features: Add habits, Mark completed, View habits, View progress

def add_habit(habits):
    user_habit = input("\nAdd habit: \n> ").strip().lower()
    if not user_habit:
        print("\nHabit cannot be empty")
        return
    if any(habit["name"] == user_habit for habit in habits):   # user_habit in habits[]:
        print("\nHabit already exist.")
        return
    
    habits.append({"name": user_habit, "completed": False})
    print("\nHabit added!")

def mark_habit(habits):
    if not habits:
        print("No habit available")
        return
    
    view_habit(habits)

    habit_num = (input("\nSelect habit number: \n> ")).strip()
    if not habit_num.isdigit():
        print("Please enter a valid number.")
        return

    habit_num_int = int(habit_num)
    if not 1 <= habit_num_int <= len(habits):
        print("Invalid habit number.")
        return

    habit = habits[habit_num_int - 1]
    if habit["completed"]:
        print("This habit is already completed.")
    else:
        habit["completed"] = True
        print(f"'{habit["name"].capitalize()}' marked completed.")

def view_habit(habits):
    if not habits:
        print("\nNo habits available yet!")
        print("Proceed to 'Add habit' to add your habits.")
    else:
        print("\nHabits: ")
        for index, habit in enumerate(habits, 1):
            status = "[✓]" if habit["completed"] else "[ ]"
            print(f"{index}. {habit["name"].capitalize()} {status}")

def view_progress(habits):
    if not habits:
        print("No habits available to track.")
        return

    total = len(habits)
    completed = sum(1 for habit in habits if habit["completed"])
    percentage = (completed / total) * 100

    print("\n\tHabit Progress")
    print(f"Total habits: {total}")
    print(f"Completed: {completed}")
    print(f"Remaining: {total - completed}")
    print(f"Progress: {percentage:.0f}%")


def habit_tracker():
    habits = []

    while True:
        print("\nMy Habit Tracker.")
        print("1. Add habit")
        print("2. Mark habit complete")
        print("3. View habits")
        print("4. View progress")
        print("0. Exit")

        user_input = input("Select your option: ").strip()

        if user_input == "1":
            add_habit(habits)
        elif user_input == "2":
            mark_habit(habits)
        elif user_input == "3":
            view_habit(habits)
        elif user_input == "4":
            view_progress(habits)
        elif user_input == "0":
            print("Thank you for using our program. See you soon")
            break
        else:
            print("Invalid option. Try again.")    
        
        input("Press Enter to continue... ")



if __name__ == "__main__":
    habit_tracker()

