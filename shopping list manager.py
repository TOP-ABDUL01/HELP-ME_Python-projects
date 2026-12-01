# Create a shopping list manager:
# - Add items
# - Display items

# Cart
items = []

# Add items
def additems():
    user_input = input("Enter your item: ")
        
    if user_input in items:
        print("Present in the cart.")
    else:
        items.append(user_input)
        print(f"Item '{user_input}', successfully added.")

# Display items in the cart
def displayitems():
    print(items)

# Loop Menu
def shopping_cart():
    
    while True:
        user_input = input("1. Add item \n2. Display items \n3. Exit \n ---> ")
        if user_input == "1":
            additems()
        elif user_input == "2":
            displayitems()
        elif user_input == "3":
            print("Thank you!")
            break
        else:
            print("Error!!! Kindly Try Again.")
            break


shopping_cart()
