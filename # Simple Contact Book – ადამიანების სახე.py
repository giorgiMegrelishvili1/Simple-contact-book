import csv

FILENAME = "contacts.csv"

# Load contacts
def load_contacts():
    contacts = []
    try:
        with open(FILENAME, newline='') as file:
            reader = csv.DictReader(file)
            for row in reader:
                contacts.append(row)
    except FileNotFoundError:
        pass
    return contacts

# Save all contacts
def save_contacts(contacts):
    with open(FILENAME, "w", newline='') as file:
        writer = csv.DictWriter(file, fieldnames=["name", "phone"])
        writer.writeheader()
        writer.writerows(contacts)

# Show all contacts
def show_contacts():
    contacts = load_contacts()
    if not contacts:
        print("No contacts found!")
        return
    for i, c in enumerate(contacts, 1):
        print(f"{i}. {c['name']} - {c['phone']}")

# Add contact
def add_contact():
    name = input("Enter name: ")
    phone = input("Enter phone: ")
    contacts = load_contacts()
    contacts.append({"name": name, "phone": phone})
    save_contacts(contacts)
    print(f"Contact '{name}' added!")

# Search contact
def search_contact():
    query = input("Enter name to search: ").lower()
    contacts = load_contacts()
    found = [c for c in contacts if query in c['name'].lower()]
    if found:
        for c in found:
            print(f"{c['name']} - {c['phone']}")
    else:
        print("No contacts found!")

# Update contact
def update_contact():
    contacts = load_contacts()
    show_contacts()
    try:
        idx = int(input("Enter contact number to update: ")) - 1
        contacts[idx]['name'] = input("Enter new name: ")
        contacts[idx]['phone'] = input("Enter new phone: ")
        save_contacts(contacts)
        print("Contact updated!")
    except (IndexError, ValueError):
        print("Invalid contact number!")

# Delete contact
def delete_contact():
    contacts = load_contacts()
    show_contacts()
    try:
        idx = int(input("Enter contact number to delete: ")) - 1
        removed = contacts.pop(idx)
        save_contacts(contacts)
        print(f"Contact '{removed['name']}' deleted!")
    except (IndexError, ValueError):
        print("Invalid contact number!")

# Main menu
def main():
    while True:
        print("\n--- Simple Contact Book ---")
        print("1. Show contacts")
        print("2. Add contact")
        print("3. Search contact")
        print("4. Update contact")
        print("5. Delete contact")
        print("6. Exit")
        choice = input("Choose an option: ")

        if choice == "1":
            show_contacts()
        elif choice == "2":
            add_contact()
        elif choice == "3":
            search_contact()
        elif choice == "4":
            update_contact()
        elif choice == "5":
            delete_contact()
        elif choice == "6":
            break
        else:
            print("Invalid choice!")

if __name__ == "__main__":
    main()
