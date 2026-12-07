# Calculator with error handling

import add_subtract_multiply_function as calculate

def level_2_calculator():
    user_input = None
    while user_input != "4":
        user_input = input("\n1. Addition \n2. Substraction \n3. Multiplication \n4. Exit \n---> ")
        if user_input in ('1', '2', '3', '4'):
            try:
                if user_input == "1":
                    print(calculate.addition())
                elif user_input == "2":
                    print(calculate.subtract())
                elif user_input == "3":
                    print(calculate.multiply())
                elif user_input == "4":
                    return "Done!!!"
            except ValueError:
                print("Accepts only integer numbers.")
        else:
            print("Select your option and try again")
            

print(level_2_calculator())

