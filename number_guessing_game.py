"""A beginner-friendly number guessing game."""

import random


LOWER_BOUND = 1
UPPER_BOUND = 100
MAX_ATTEMPTS = 7


def get_guess():
    """Ask for a whole number in the allowed range."""
    while True:
        try:
            guess = int(input(f"Your guess ({LOWER_BOUND}-{UPPER_BOUND}): "))
        except ValueError:
            print("Please enter a whole number.")
            continue

        if LOWER_BOUND <= guess <= UPPER_BOUND:
            return guess

        print(f"Choose a number from {LOWER_BOUND} to {UPPER_BOUND}.")


def play_game():
    """Run one round of the game."""
    secret_number = random.randint(LOWER_BOUND, UPPER_BOUND)
    attempts = 0

    print(f"\nI'm thinking of a number from {LOWER_BOUND} to {UPPER_BOUND}.")
    print(f"You have {MAX_ATTEMPTS} guesses. Good luck!")

    while attempts < MAX_ATTEMPTS:
        guess = get_guess()
        attempts += 1

        if guess == secret_number:
            print(f"You got it in {attempts} guess(es)! 🎉")
            return

        if guess < secret_number:
            print("Too low. Try a higher number.")
        else:
            print("Too high. Try a lower number.")

        remaining = MAX_ATTEMPTS - attempts
        if remaining:
            print(f"Guesses left: {remaining}")

    print(f"Game over! The number was {secret_number}.")


def main():
    """Play rounds until the player chooses to stop."""
    print("Welcome to the Number Guessing Game!")

    while True:
        play_game()
        play_again = input("\nWould you like to play again? (y/n): ").strip().lower()
        if play_again not in ("y", "yes"):
            print("Thanks for playing. See you next time!")
            break


if __name__ == "__main__":
    main()
