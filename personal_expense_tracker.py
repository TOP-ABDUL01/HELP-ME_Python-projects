# Personal Expense Tracker
# Features:
# - Add expense
# - Show expenses
# - Calculate total spending
# Example:
# - Coffee: 4
# - Lunch: 12
# - Book: 20

# Total: 36 

def add_expense(expenses):
    name = input('Expense name: ').title()
    amount = int(input('Amount: '))
    expenses.append((name, amount))
    print('Expense added successfully!')

def show_expense(expenses):
    if not expenses:
        print('No expenses recorded.')
    else:
        print("\nExpenses:")
        for index, each in enumerate(expenses, 1):
            name, amount = each
            print(f"{index}. {name}: ${amount}")

def total_expense(expenses):
    total = 0
    for _, amount in expenses:
        total += amount
    print(f'Total expenses: ${total}')


def main():
    expenses = []

    while True:
        print('\nPersonal Expense Tracker')
        print('1. Add expense')
        print('2. Show expenses')
        print('3. Total expenses')
        print('4. Exit')
        
        user_input = input('Choose an option: ')

        if user_input == "1":
            add_expense(expenses)
            input('\nClick any key to continue. ')
        elif user_input == "2":
            show_expense(expenses)
            input('\nClick any key to continue. ')
        elif user_input == "3":
            total_expense(expenses)
            input('\nClick any key to continue. ')
        elif user_input == "4":
            print('Thank you!')
            break
        else:
            print(input('Invalid option. Try again.'))



if __name__ == "__main__":
    main()




