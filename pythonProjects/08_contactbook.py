contacts = {}

def show_menu():
    print("\n-- Contack Book Menu ---")
    print("1. Add Contact")
    print("2. View Contacts")
    print("3. Search Contact")
    print("4. Edit Contact")
    print("5. Delete Contact")
    print("6. exit")

def add_contact():
    name= input("Enter Contact name: ")
    phone = input("Enter contact number: ")
    email = input("Enter your Email: ")
    contacts[name] = {"phone": phone, "email": email}
    print(f"Contact {name} has been added to your contact book sucessfully!")

def view_contacts():
    if contacts:
        print("\n--- Contact List ---")
        for name, details in contacts.items():
            print(f"Name :{name}")
            print(f"phone: {details['phone']}")
        else:
            print("Your contact book is empty.")

def search_contact():
    name = input("Enter the name of the contact you want to search: ")
    if name in contacts:
        print(f"\n--- Contact Details for {name} ---")
        print(f"Phone: {contacts[name]['phone']}")
        print(f"Email: {contacts[name]['email']}")
    else:
        print(f"Contact {name} not found in your contact book.")

def edit_contact():
    name = input("Enter the name of the contact you want to edit: ")

    if name in contacts:
        phone = input("Enter new phone number: ")
        email = input("Enter new email address: ")
        print(f"Contact {name} has been updated successfully!")
    else:
        print(f"Contact {name} not found in your contact book.")

def delete_contact():
    name = input("Enter the name of the contact you want to delete: ")
    if name in contacts:
        del contacts[name]
        print(f"Contact {name} has been deleted from your contact book.")
    else:
        print(f"Contact {name} not found in your contact book.")

while True:
    show_menu()
    choice = input("Enter your choice (1-6): ")
    if choice == "1":
        add_contact()
    elif choice == "2":
            view_contacts()
    elif choice == "3":
            search_contact()
    elif choice == "4":
            edit_contact()
    elif choice == "5":
            delete_contact()
    elif choice == "6":         
            print("Thank you for using the contact book. Goodbye!")
            break
    else:
        print("Invalid choice. Please try again.")
    