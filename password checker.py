# Create a password checker.
# Requirements:
# - Correct password → Access Granted
# - Wrong password → Access Denied

user_input = input("Password: ")

if user_input == "meandyou":
    print("Correct password -> Access Granted")
else:
    print("Wrong password -> Access Denied")