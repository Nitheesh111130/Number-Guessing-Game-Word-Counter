import random
import string
from collections import Counter


def display_menu():
    """Display the main menu of the application."""
    print("\n========================================")
    print("     NUMBER GUESSING GAME & WORD COUNTER")
    print("========================================\n")
    print("1. Number Guessing Game")
    print("2. Word Counter")
    print("3. Exit\n")


def play_number_guessing_game(best_score):
    """Run the Number Guessing Game and return the updated session best score."""
    while True:
        print("\n----------------------------------------")
        print("          NUMBER GUESSING GAME")
        print("----------------------------------------")
        print("I have picked a number between 1 and 100.")
        print("You have 7 attempts to guess it.")
        print("Starting Score: 100 (minus 10 per wrong guess)\n")

        secret_number = random.randint(1, 100)
        max_attempts = 7
        attempts_used = 0
        score = 100
        guessed_correctly = False

        # Loop until the player guesses correctly or runs out of attempts
        while attempts_used < max_attempts:
            user_input = input("Enter your guess (1-100): ").strip()

            # Check if the input is a valid integer
            try:
                guess = int(user_input)
            except ValueError:
                print("Invalid input! Please enter a whole number.")
                continue

            # Check if the number is within the allowed range
            if guess < 1 or guess > 100:
                print("Invalid input! Please enter a number between 1 and 100.")
                continue

            # Count only valid attempts
            attempts_used += 1
            remaining_attempts = max_attempts - attempts_used

            if guess == secret_number:
                attempt_word = "attempt" if attempts_used == 1 else "attempts"
                print(f"Correct! You guessed the number in {attempts_used} {attempt_word}.")
                guessed_correctly = True
                break
            elif guess > secret_number:
                print("Too High!")
                score = max(0, score - 10)
                print(f"Remaining attempts: {remaining_attempts}\n")
            else:
                print("Too Low!")
                score = max(0, score - 10)
                print(f"Remaining attempts: {remaining_attempts}\n")

        # Reveal the number if all attempts were used
        if not guessed_correctly:
            print(f"Game Over! You used all {max_attempts} attempts.")
            print(f"The correct number was: {secret_number}")

        # Update the best score for the current session
        if best_score is None or score > best_score:
            best_score = score

        print(f"Final Score: {score}")
        print(f"Best Score (this session): {best_score}")

        # Ask whether the player wants to play again
        while True:
            play_again = input("\nDo you want to play again? (yes/no): ").strip().lower()
            if play_again in ("yes", "y"):
                break
            elif play_again in ("no", "n"):
                print("\nReturning to the main menu...")
                return best_score
            else:
                print("Please enter 'yes' or 'no'.")


def count_words(filename="sample.txt"):
    """Read sample.txt and display total words, unique words, and top 10 words."""
    print("\n----------------------------------------")
    print("              WORD COUNTER")
    print("----------------------------------------")

    # Open the file safely using UTF-8 encoding
    try:
        with open(filename, "r", encoding="utf-8") as file:
            text = file.read()
    except FileNotFoundError:
        print(f"Error: The file '{filename}' was not found.")
        print("Please make sure 'sample.txt' is in the same folder as main.py.")
        return

    # Check if the file is empty or contains only whitespace
    if not text.strip():
        print(f"The file '{filename}' is empty. There are no words to count.")
        return

    # Convert text to lowercase so words are counted consistently
    text = text.lower()

    # Remove punctuation using str.translate() and string.punctuation
    punctuation_table = str.maketrans("", "", string.punctuation)
    cleaned_text = text.translate(punctuation_table)

    # Split the cleaned text into a list of words
    words = cleaned_text.split()

    # Handle files that contain only punctuation characters
    if not words:
        print(f"No valid words were found in '{filename}' after removing punctuation.")
        return

    # Count word frequencies using collections.Counter
    word_counts = Counter(words)
    total_words = len(words)
    unique_words = len(word_counts)
    top_words = word_counts.most_common(10)

    print(f"File analyzed     : {filename}")
    print(f"Total word count  : {total_words}")
    print(f"Unique word count : {unique_words}\n")
    print("Top 10 Most Common Words:")

    # Set column width dynamically so word counts stay neatly aligned
    word_width = max(12, max(len(word) for word, _ in top_words) + 2)
    divider = "-" * (6 + word_width + 7)

    print(divider)
    print(f"{'Rank':<6}{'Word':<{word_width}}{'Count':>7}")
    print(divider)

    for rank, (word, count) in enumerate(top_words, start=1):
        print(f"{rank:<6}{word:<{word_width}}{count:>7}")

    print(divider)


def main():
    """Run the main menu loop."""
    best_score = None

    while True:
        display_menu()
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            best_score = play_number_guessing_game(best_score)
        elif choice == "2":
            count_words("sample.txt")
        elif choice == "3":
            print("\nThank you for using Number Guessing Game & Word Counter. Goodbye!")
            break
        else:
            print("\nInvalid choice! Please enter 1, 2, or 3.")


if __name__ == "__main__":
    main()
