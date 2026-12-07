import csv
from pathlib import Path

DATA_FILE = Path(__file__).parent / "contacts.csv"
FIELDS = ["name", "phone", "email"]


def load_contacts():
    """Load contacts from the CSV file, or return an empty list."""
    if not DATA_FILE.exists():
        return []

    with DATA_FILE.open("r", newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def save_contacts(contacts):
    """Write the contact list to the CSV file."""
    with DATA_FILE.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(contacts)


def add_contact(contacts):
    name = input("Name: ").strip()
    if not name:
        print("Name cannot be empty.")
        return

    phone = input("Phone (optional): ").strip()
    email = input("Email (optional): ").strip()

    contacts.append({"name": name, "phone": phone, "email": email})
    save_contacts(contacts)
    print("Contact saved.")


def view_contacts(contacts):
    if not contacts:
        print("Your contact book is empty.")
        return

    print("\n--- Contacts ---")
    for number, contact in enumerate(contacts, start=1):
        print(
            f"{number}. {contact['name']} | "
            f"Phone: {contact['phone'] or 'Not provided'} | "
            f"Email: {contact['email'] or 'Not provided'}"
        )


def search_contacts(contacts):
    query = input("Search by name: ").strip().casefold()
    if not query:
        print("Enter a name to search for.")
        return

    matches = [
        contact for contact in contacts
        if query in contact["name"].casefold()
    ]

    if not matches:
        print("No matching contacts found.")
        return

    for contact in matches:
        print(
            f"{contact['name']} | "
            f"Phone: {contact['phone'] or 'Not provided'} | "
            f"Email: {contact['email'] or 'Not provided'}"
        )


def main():
    contacts = load_contacts()

    while True:
        print("\n=== Contact Book ===")
        print("1. Add contact")
        print("2. View contacts")
        print("3. Search contacts")
        print("4. Exit")

        choice = input("Choose an option (1-4): ").strip()

        if choice == "1":
            add_contact(contacts)
        elif choice == "2":
            view_contacts(contacts)
        elif choice == "3":
            search_contacts(contacts)
        elif choice == "4":
            print("Contacts are saved. Goodbye!")
            break
        else:
            print("Invalid choice. Enter a number from 1 to 4.")


if __name__ == "__main__":
    main()
