# Contact Management System

contacts = {}    # Dictionary to store name: phone number

def add_contact():
    name = input("Enter name: ")
    phone = input("Enter phone number: ")
    contacts[name] = phone
    print("Contact added successfully!\n")

def search_contact():
    name = input("Enter name to search: ")
    if name in contacts:
        print(f"Name: {name}, Phone: {contacts[name]}\n")
    else:
        print("Contact not found!\n")

def display_contacts():
    if not contacts:
        print("No contacts available!\n")
    else:
        print("\n--- All Contacts ---")
        for name, phone in contacts.items():
            print(f"Name: {name}, Phone: {phone}")
        print()

def main():
    while True:
        print("----- Contact Management System -----")
        print("1. Add Contact")
        print("2. Search Contact")
        print("3. Display All Contacts")
        print("4. Exit")

        choice = input("Enter your choice (1-4): ")

        if choice == "1":
            add_contact()
        elif choice == "2":
            search_contact()
        elif choice == "3":
            display_contacts()
        elif choice == "4":
            print("Exiting... Thank you!")
            break
        else:
            print("Invalid choice! Please enter again.\n")

main()
