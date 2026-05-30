import random

HANGMAN_PICS = [
    """
     +---+
         |
         |
         |
        ===
    """,
    """
     +---+
     O   |
         |
         |
        ===
    """,
    """
     +---+
     O   |
     |   |
         |
        ===
    """,
    """
     +---+
     O   |
    /|   |
         |
        ===
    """,
    """
     +---+
     O   |
    /|\\  |
         |
        ===
    """,
    """
     +---+
     O   |
    /|\\  |
    /    |
        ===
    """,
    """
     +---+
     O   |
    /|\\  |
    / \\  |
        ===
    """
]

WORDS = {
    "Programming": [
        "python", "github", "developer", "software",
        "computer", "database", "keyboard", "monitor"
    ],
    "Animals": [
        "elephant", "tiger", "lion", "monkey",
        "giraffe", "zebra", "rabbit", "dolphin"
    ],
    "Countries": [
        "india", "canada", "japan", "brazil",
        "germany", "france", "australia", "nepal"
    ]
}


def choose_category():
    print("\n📂 Select Category")
    categories = list(WORDS.keys())

    for i, category in enumerate(categories, start=1):
        print(f"{i}. {category}")

    while True:
        choice = input("Enter choice: ")

        if choice.isdigit() and 1 <= int(choice) <= len(categories):
            return categories[int(choice) - 1]

        print("❌ Invalid choice. Try again.")


def choose_difficulty():
    print("\n🎯 Select Difficulty")
    print("1. Easy (8 lives)")
    print("2. Medium (6 lives)")
    print("3. Hard (4 lives)")

    while True:
        choice = input("Enter choice: ")

        if choice == "1":
            return 8
        elif choice == "2":
            return 6
        elif choice == "3":
            return 4

        print("❌ Invalid choice.")


def play_game():
    score = 0

    category = choose_category()
    word = random.choice(WORDS[category])

    lives = choose_difficulty()

    guessed_letters = []

    print("\n" + "=" * 50)
    print("🎮 HANGMAN GAME STARTED")
    print("=" * 50)
    print(f"📂 Category: {category}")

    while lives > 0:

        print(HANGMAN_PICS[6 - min(lives, 6)])

        display_word = ""

        for letter in word:
            if letter in guessed_letters:
                display_word += letter + " "
            else:
                display_word += "_ "

        print("\nWord:", display_word)

        if "_" not in display_word:
            score += 10
            print("\n🎉 Congratulations!")
            print("🏆 You guessed the word:", word)
            print("⭐ Score:", score)
            return

        guess = input("\nEnter a letter: ").lower()

        if len(guess) != 1 or not guess.isalpha():
            print("⚠ Enter only one alphabet.")
            continue

        if guess in guessed_letters:
            print("⚠ Letter already guessed.")
            continue

        guessed_letters.append(guess)

        if guess in word:
            print("✅ Correct Guess!")
        else:
            lives -= 1
            print("❌ Wrong Guess!")
            print("❤️ Lives Left:", lives)

    print(HANGMAN_PICS[6])

    print("\n💀 GAME OVER!")
    print("The word was:", word)
    print("⭐ Score:", score)


def main():
    print("=" * 50)
    print("🎮 WELCOME TO HANGMAN GAME 🎮")
    print("=" * 50)

    while True:
        play_game()

        choice = input("\n🔄 Play Again? (y/n): ").lower()

        if choice != "y":
            print("\n👋 Thanks for playing!")
            break


if __name__ == "__main__":
    main()