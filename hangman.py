import random

# List of words
words = [
    "python",
    "computer",
    "developer",
    "github",
    "programming",
    "keyboard",
    "monitor",
    "internet",
    "software",
    "database"
]

# Select random word
word = random.choice(words)

# Store guessed letters
guessed_letters = []

# Number of attempts
attempts = 6

print("=" * 40)
print("🎮 WELCOME TO HANGMAN GAME 🎮")
print("=" * 40)

while attempts > 0:

    display_word = ""

    # Show guessed letters and hide others
    for letter in word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("\nWord:", display_word)

    # Check win condition
    if "_" not in display_word:
        print("\n🎉 Congratulations! You guessed the word!")
        break

    # User input
    guess = input("Enter a letter: ").lower()

    # Validate input
    if len(guess) != 1 or not guess.isalpha():
        print("⚠ Please enter a single letter.")
        continue

    # Check duplicate guesses
    if guess in guessed_letters:
        print("⚠ You already guessed that letter.")
        continue

    guessed_letters.append(guess)

    # Wrong guess
    if guess not in word:
        attempts -= 1
        print("❌ Wrong Guess!")
        print("❤️ Lives Left:", attempts)
    else:
        print("✅ Correct Guess!")

# Game over
if attempts == 0:
    print("\n💀 Game Over!")
    print("The word was:", word)

print("\nThanks for playing! 🎮")