# Secure Login System

USERNAME = "admin"
PASSWORD = "python123"
MAX_ATTEMPTS = 3


def authenticate(username, password):
    return username == USERNAME and password == PASSWORD


def login():
    attempts = 0

    print("\n========== USER LOGIN ==========")

    while attempts < MAX_ATTEMPTS:

        username = input("Enter username: ").strip()
        password = input("Enter password: ")

        if not username or not password:
            print("Username and password cannot be empty.")
            continue

        if authenticate(username, password):
            print("\nLogin Successful!")
            print("Welcome to your account.")
            return

        attempts += 1
        remaining = MAX_ATTEMPTS - attempts

        print("Invalid username or password.")

        if remaining > 0:
            print(f"Attempts remaining: {remaining}")

    print("\nAccount Locked!")
    print("Maximum login attempts exceeded.")


def main():
    login()


if __name__ == "__main__":
    main()