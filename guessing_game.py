# Number Guessing Game

import random


def play_game():
    secret_number = random.randint(1, 20)
    attempts = 0

    print("\n========== NUMBER GUESSING GAME ==========")
    print("Guess a number between 1 and 20.")

    while True:
        try:
            guess = int(input("\nEnter your guess: "))
            attempts += 1

            if guess < 1 or guess > 20:
                print("Choose a number between 1 and 20.")
                attempts -= 1
                continue

            if guess < secret_number:
                print("Too low! Try again.")

            elif guess > secret_number:
                print("Too high! Try again.")

            else:
                print("\nCongratulations! You guessed correctly.")
                print(f"Secret Number: {secret_number}")
                print(f"Total Attempts: {attempts}")
                break

        except ValueError:
            print("Invalid input. Enter a whole number.")


def main():
    play_game()


if __name__ == "__main__":
    main()