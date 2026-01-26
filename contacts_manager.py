import json
import re
import csv
from datetime import datetime

FILE_NAME = "contacts_data.json"

# ---------------- VALIDATION FUNCTIONS ----------------

def validate_phone(phone):
    digits = re.sub(r"\D", "", phone)
    if 10 <= len(digits) <= 15:
        return True, digits
    return False, None

def validate_email(email):
    if email == "":
        return True
    pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
    return re.match(pattern, email) is not None

# ---------------- FILE OPERATIONS ----------------

def load_contacts():
    try:
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return {}

def save_contacts(contacts):
    with open(FILE_NAME, "w") as file:
        json.dump(contacts, file, indent=4)

# ---------------- CRUD FUNCTIONS ----------------

def add_contact(contacts):
    name = input("Enter Name: ").strip()
    if not name:
        print("❌ Name cannot be empty")
        return

    if name in contacts:
        print("❌ Contact already exists")
        return

    phone = input("Enter Phone: ")
    valid, phone = validate_phone(phone)
    if not valid:
        print("❌ Invalid phone number")
        return

    email = input("Enter Email (optional): ").strip()
    if not validate_email(email):
        print("❌ Invalid email")
        return

    group = input("Enter Group (Friends/Work/Family): ").strip() or "Other"

    contacts[name] = {
        "phone": phone,
        "email": email,
        "group": group,
        "created": datetime.now().isoformat()
    }

    save_contacts(contacts)
    print("✅ Contact Added")

def search_contact(contacts):
    term = input("Enter name to search: ").lower()
    found = False

    for name, info in contacts.items():
        if term in name.lower():
            print(f"\n👤 {name}")
            print(f"📞 {info['phone']}")
            print(f"📧 {info['email']}")
            print(f"👥 {info['group']}")
            found = True

    if not found:
        print("❌ No contact found")

def update_contact(contacts):
    name = input("Enter name to update: ")
    if name not in contacts:
        print("❌ Contact not found")
        return

    phone = input("Enter new phone: ")
    valid, phone = validate_phone(phone)
    if not valid:
        print("❌ Invalid phone")
        return

    email = input("Enter new email: ").strip()
    group = input("Enter new group: ").strip()

    contacts[name]["phone"] = phone
    contacts[name]["email"] = email
    contacts[name]["group"] = group
    contacts[name]["updated"] = datetime.now().isoformat()

    save_contacts(contacts)
    print("✅ Contact Updated")

def delete_contact(contacts):
    name = input("Enter name to delete: ")
    if name in contacts:
        confirm = input("Are you sure? (y/n): ").lower()
        if confirm == "y":
            del contacts[name]
            save_contacts(contacts)
            print("✅ Contact Deleted")
    else:
        print("❌ Contact not found")

def display_all(contacts):
    if not contacts:
        print("No contacts available")
        return

    for name, info in contacts.items():
        print("\n---------------------")
        print(f"👤 {name}")
        print(f"📞 {info['phone']}")
        print(f"📧 {info['email']}")
        print(f"👥 {info['group']}")

# ---------------- EXPORT CSV ----------------

def export_csv(contacts):
    with open("contacts.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Name", "Phone", "Email", "Group"])

        for name, info in contacts.items():
            writer.writerow([name, info["phone"], info["email"], info["group"]])

    print("✅ Exported to contacts.csv")

# ---------------- MENU ----------------

def menu():
    contacts = load_contacts()

    while True:
        print("\n====== CONTACT MANAGEMENT SYSTEM ======")
        print("1. Add Contact")
        print("2. Search Contact")
        print("3. Update Contact")
        print("4. Delete Contact")
        print("5. View All Contacts")
        print("6. Export to CSV")
        print("7. Exit")

        choice = input("Enter choice (1-7): ")

        if choice == "1":
            add_contact(contacts)
        elif choice == "2":
            search_contact(contacts)
        elif choice == "3":
            update_contact(contacts)
        elif choice == "4":
            delete_contact(contacts)
        elif choice == "5":
            display_all(contacts)
        elif choice == "6":
            export_csv(contacts)
        elif choice == "7":
            print("👋 Exiting Program")
            break
        else:
            print("❌ Invalid choice")

# ---------------- RUN ----------------
menu()
