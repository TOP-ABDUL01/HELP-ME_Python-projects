# Create a note taking app:
# - Save notes
# - Read notes

note_taking_app_folder = "note_taking_app_folder/"

# Write into a file
def write_file():
    file_name = input('Enter the file name: ')
    with open(f'{note_taking_app_folder + file_name}', 'w') as write_file:
        notes = input('Notes \n')
        write_file.write(notes)
        print("Notes added successfully.")

# Read a file
def read_file():
    file_name = input('Enter the file name: ')
    try:
        with open(f'{note_taking_app_folder + file_name}', 'r') as read_file:
            notes = read_file.read()
            print(notes)
    except FileNotFoundError as E:
        print(E)


def note_taking_app():
    print('Note Taking App\n')

    user_input = input('1. Save a note \n2. Read a note \n3. Exit \n---> ')
    if user_input == "1":
        write_file()
    elif user_input == "2":
        read_file()
    elif user_input == "3":
        print('Thanks for using our app.')
    else:
        print('Try again.')

note_taking_app()





