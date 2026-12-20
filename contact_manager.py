# Contact Manager
# Features: Add contacts, Search contacts, Delete contacts


def add_contact(contact_book):
    print("\nNew contact")
    name = input("Name: ").strip().lower()
    phone_no = input("Phone number: ").strip()

    if not name:
        print("Name cannot be empty.")
        return
    if not phone_no:
        print("Phone number cannot be empty.")
        return
    if not phone_no.isdigit():
        print("Phone number must contain only digits.")
        return
    if len(phone_no) != 12:
        print("Phone number should be 12 digits.")
        return
    if name in contact_book:
        print(f"{name.title()} already exists.")
        return
    
    contact_book[name] = phone_no
    print(f"'{name.title()}' added successfully!")

def search_contact(contact_book):
    if not contact_book:
        print("Contact book is empty.")
        return
    
    search_for = input("\nSearch contact: ").strip().lower()
    if search_for not in contact_book:
        print(f"'{search_for.title()}' does not exist")
        return
    
    print(f"Name: {search_for.title()}")
    print(f"Phone Number: {contact_book[search_for]}")

def delete_contact(contact_book):
    if not contact_book:
        print("Contact book is empty.")
        return
    
    print("Delete this contact ")
    delete_for = input("Name: ").strip().lower()
    if delete_for not in contact_book:
        print(f"{delete_for.title()} not found")
        return
    
    del contact_book[delete_for]
    print(f"{delete_for.title()} deleted successfully.")


def contact_manager():
    contact_book = {}

    while True:
        print("\nContact Manager.")
        print("1. Add contact")
        print("2. Search contact")
        print("3. Delete contact")
        print("0. Exit")

        user_input = input("Select your option: ")

        if user_input == "1":
            add_contact(contact_book)
        elif user_input == "2":
            search_contact(contact_book)
        elif user_input == "3":
            delete_contact(contact_book)
        elif user_input == "0":
            print("Thanks!")
            break
        else:
            print("Invalid Option. Try again.")

        input("\nPress Enter to continue...")


if __name__ == "__main__":
    contact_manager()



