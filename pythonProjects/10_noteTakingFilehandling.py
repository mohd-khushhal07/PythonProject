from datetime import datetime
#step 1: define file name

FILE_NAME = "myNotes.txt"

#step 2: show menu

def showmenu():
    print("\n--- Note Taking Application ---")
    print("1. Add a note")
    print("2. View notes")
    print("3.Delete all notes")
    print("4. Exit")

#step 3: add a note

def add_note():
    note = input("Enter your note: ")
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S ")
    with open(FILE_NAME, "a") as file:
        file.write(f'[{timestamp}]{ note}\n')
    print("Note added successfully!")

#step 4: view all notes

def view_notes():
    try:
        with open (FILE_NAME, 'r') as file:
            content = file.read()
            if content:
                print("\n--- Your Notes ---")
                print(content)
            else:
                print("\nNo notes found.")
    except FileNotFoundError:
        print("\nNo notes found.")

#step 5: delete all notes

def delete_notes():
    confirmation = input("Are you sure you want to delete all notes? (yes/no): ")
    if confirmation.lower() == "yes":
        with open(FILE_NAME, "w") as file:
            pass  # Clear the file content
        print("All notes deleted successfully!")
    else:
        print("Deletion canceled.")

#step 6: main program loop

while True:
    showmenu()
    choice = input("Enter your choice (1-4): ")

    if choice == "1":
        add_note()
    elif choice == "2":
        view_notes()
    elif choice == "3":
        delete_notes()
    elif choice == "4":
        print("Exiting the application. Goodbye!")
        break
    else:
        print("Invalid choice. Please try again.")