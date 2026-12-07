# Multiplication Table Generator


def generate_table(number, limit):
    print(f"\n========== MULTIPLICATION TABLE: {number} ==========")

    for i in range(1, limit + 1):
        result = number * i
        print(f"{number:>3} x {i:>2} = {result:>4}")

    print("=" * 52)


def main():
    print("Welcome to Multiplication Table Generator")

    try:
        number = int(input("Enter a number: "))
        limit = int(input("Enter table length: "))

        if number < 0 or limit <= 0:
            print("Please enter a non-negative number and a positive length.")
            return

        generate_table(number, limit)

    except ValueError:
        print("Error: Please enter valid whole numbers.")


if __name__ == "__main__":
    main()