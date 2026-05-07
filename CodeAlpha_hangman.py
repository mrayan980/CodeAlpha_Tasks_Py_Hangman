import random

# ─────────────────────────────────────────────
#  TASK 1 — Hangman Game  | 
# ─────────────────────────────────────────────

WORDS = ["python", "laptop", "hangman", "keyboard", "program"]

HANGMAN_STAGES = [
    """
       -----
       |   |
           |
           |
           |
           |
    =========
    """,
    """
       -----
       |   |
       O   |
           |
           |
           |
    =========
    """,
    """
       -----
       |   |
       O   |
       |   |
           |
           |
    =========
    """,
    """
       -----
       |   |
       O   |
      /|   |
           |
           |
    =========
    """,
    """
       -----
       |   |
       O   |
      /|\\  |
           |
           |
    =========
    """,
    """
       -----
       |   |
       O   |
      /|\\  |
      /    |
           |
    =========
    """,
    """
       -----
       |   |
       O   |
      /|\\  |
      / \\  |
           |
    =========
    """,
]


def display_state(word, guessed_letters, wrong_count):
    """Print the hangman figure, word progress, and wrong guesses."""
    print(HANGMAN_STAGES[wrong_count])
    # Show word with blanks
    display = " ".join(
        letter if letter in guessed_letters else "_" for letter in word
    )
    print(f"  Word: {display}")
    print(f"  Wrong guesses ({wrong_count}/6): {', '.join(sorted(guessed_letters - set(word))) or '-'}")
    print()


def play():
    word = random.choice(WORDS)
    guessed_letters = set()
    max_wrong = 6
    wrong_count = 0

    print("\n" + "=" * 40)
    print("       Welcome to HANGMAN!")
    print("=" * 40)
    print(f"  The word has {len(word)} letters. Good luck!\n")

    while True:
        display_state(word, guessed_letters, wrong_count)

        # Win check
        if all(letter in guessed_letters for letter in word):
            print(f"  🎉 You WIN! The word was: '{word.upper()}'")
            break

        # Loss check
        if wrong_count >= max_wrong:
            print(f"  💀 Game over! The word was: '{word.upper()}'")
            break

        # Get input
        guess = input("  Enter a letter: ").strip().lower()

        if len(guess) != 1 or not guess.isalpha():
            print("  ⚠  Please enter a single letter.\n")
            continue

        if guess in guessed_letters:
            print(f"  ⚠  You already guessed '{guess}'. Try another.\n")
            continue

        guessed_letters.add(guess)

        if guess in word:
            print(f"  ✅ '{guess}' is in the word!\n")
        else:
            wrong_count += 1
            print(f"  ❌ '{guess}' is NOT in the word.\n")

    # Play again?
    again = input("\n  Play again? (y/n): ").strip().lower()
    if again == "y":
        play()
    else:
        print("  Thanks for playing! Goodbye.\n")


if __name__ == "__main__":
    play()
