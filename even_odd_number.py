# Even and Odd Number Analyzer


def analyze_numbers():
    try:
        number = int(input("Enter a positive number: "))

        if number <= 0:
            print("Error: Enter a number greater than zero.")
            return

        even_numbers = []
        odd_numbers = []

        for value in range(1, number + 1):

            if value % 2 == 0:
                even_numbers.append(value)
            else:
                odd_numbers.append(value)

        print("\n========== ANALYSIS RESULT ==========")

        print("Even numbers:", even_numbers)
        print("Odd numbers:", odd_numbers)

        print("Total even numbers:", len(even_numbers))
        print("Total odd numbers:", len(odd_numbers))

        print("Total numbers analyzed:", number)

        print("=====================================")

    except ValueError:
        print("Error: Please enter a valid whole number.")


def main():
    print("Welcome to Even and Odd Number Analyzer")
    analyze_numbers()


if __name__ == "__main__":
    main()