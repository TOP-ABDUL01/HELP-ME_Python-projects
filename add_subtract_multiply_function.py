# Create:
# - Addition function
# - Subtraction function
# - Multiplication function

# Addition funtion
def addition():
    print("__Addition__")
    user_input_1 = int(input("Value 1: "))
    user_input_2 = int(input("Value 2: "))
    result = user_input_1 + user_input_2
    return f"Result: {result}"

# Subtraction function
def subtract():
    print("__Subtraction__")
    user_input_1 = int(input("Value 1: "))
    user_input_2 = int(input("Value 2: "))
    result = user_input_1 - user_input_2
    return f"Result: {result}"

# Multiplication function
def multiply():
    print("__Multiplication__")
    user_input_1 = int(input("Value 1: "))
    user_input_2 = int(input("Value 2: "))
    result = user_input_1 * user_input_2
    return f"Result: {result}"

if __name__ == "__main__":
    print(addition())
    print(subtract())
    print(multiply())
