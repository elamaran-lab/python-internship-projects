import random
import re
from collections import Counter


def get_int(prompt: str, min_val: int | None = None, max_val: int | None = None) -> int:
    while True:
        raw = input(prompt).strip()
        try:
            value = int(raw)
        except ValueError:
            print("Invalid input. Please enter a whole number.")
            continue

        if min_val is not None and value < min_val:
            print(f"Please enter a number >= {min_val}.")
            continue
        if max_val is not None and value > max_val:
            print(f"Please enter a number <= {max_val}.")
            continue
        return value


def number_guessing_game() -> None:
    print("\n--- Number Guessing Game ---")
    print("1. Easy (1 to 20, 7 attempts)")
    print("2. Medium (1 to 50, 6 attempts)")
    print("3. Hard (1 to 100, 5 attempts)")

    difficulty = get_int("Choose difficulty (1-3): ", 1, 3)
    settings = {
        1: (20, 7),
        2: (50, 6),
        3: (100, 5),
    }
    max_num, attempts = settings[difficulty]
    secret = random.randint(1, max_num)

    for attempt in range(1, attempts + 1):
        guess = get_int(f"Attempt {attempt}/{attempts} - Guess (1-{max_num}): ", 1, max_num)
        if guess == secret:
            print(f"Correct! You guessed {secret} in {attempt} attempt(s).")
            return
        if guess < secret:
            print("Too low.")
        else:
            print("Too high.")

    print(f"Out of attempts! The number was {secret}.")


def word_counter() -> None:
    print("\n--- Word Counter ---")
    print("Enter your text (press Enter on an empty line to finish):")

    lines = []
    while True:
        line = input()
        if line == "":
            break
        lines.append(line)

    text = "\n".join(lines)
    if not text.strip():
        print("No text provided.")
        return

    words = re.findall(r"\b\w+(?:'\w+)?\b", text.lower())
    char_count = len(text)
    char_no_spaces = len(text.replace(" ", "").replace("\n", "").replace("\t", ""))
    line_count = len(lines)
    sentence_count = len([s for s in re.split(r"[.!?]+", text) if s.strip()])
    unique_words = len(set(words))

    print(f"Lines: {line_count}")
    print(f"Characters (with spaces): {char_count}")
    print(f"Characters (without spaces): {char_no_spaces}")
    print(f"Sentences (approx.): {sentence_count}")
    print(f"Total words: {len(words)}")
    print(f"Unique words: {unique_words}")

    if words:
        top_words = Counter(words).most_common(5)
        print("Top words:", ", ".join(f"{word} ({count})" for word, count in top_words))


def main() -> None:
    while True:
        print("\n=== Project 02: Python Utilities ===")
        print("1. Number Guessing Game")
        print("2. Word Counter")
        print("3. Exit")

        choice = input("Select an option (1-3): ").strip()
        if choice == "1":
            number_guessing_game()
        elif choice == "2":
            word_counter()
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")

if __name__ == "__main__":
    main()
