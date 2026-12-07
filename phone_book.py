# Contact Management System

contacts = {
    "John": "08012345678",
    "Mary": "08123456789",
    "David": "09012345678",
    "Sarah": "07012345678"
}


def display_contacts():
    print("\n========== CONTACT LIST ==========")

    for name, phone in contacts.items():
        print(f"Name: {name:<10} Phone: {phone}")

    print("==================================")


def search_contact():
    name = input("\nEnter contact name: ").strip()

    if not name:
        print("Error: Name cannot be empty.")
        return

    for contact_name, phone in contacts.items():
        if contact_name.lower() == name.lower():
            print("\nContact Found!")
            print(f"Name: {contact_name}")
            print(f"Phone: {phone}")
            return

    print("Contact not found.")


def main():
    print("Welcome to Contact Management System")

    display_contacts()
    search_contact()


if __name__ == "__main__":
    main()