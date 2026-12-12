# Create a contact book with:
# - Name
# - Phone number
# Display a contact
# Display all contact.

contact_lists = {}

def add_contact():
    name = input("Name: ")
    phone = input("Phone Number: ")
    contact_lists[name] = phone
    print(f'{name} was successfully added.')

def display_contact():
    name = input("Name: ")
    if name in contact_lists:
        phone = contact_lists.get(name)
        print(f'Name: {name} \nPhone Number: {phone}')
    else:
        print(f'{name} not found.')

def display_all_contacts():
    for index, book in enumerate(contact_lists.items(),1):
        name, phone = book
        print(f'{index} Name: {name} \n  Phone Number: {phone}')
    else:
        print ('Contact list is empty.')

def phone():
    user_input = None

    while user_input != '9':
        user_input = input("\n1. Add new contact \n2. Display a certain contact \n3. Displat all contacts \n9. Exit \n---> Enter your option: ")
        if user_input == '1':
            add_contact()
            input("Press enter to continue ")
        elif user_input == '2':
            display_contact()
            input("Press enter to continue ")
        elif user_input == '3':
            display_all_contacts()
            input("Press enter to continue ")
        elif user_input == '9':
            print("Roger out!")
        else:
            print('Error!')
            break

phone()
