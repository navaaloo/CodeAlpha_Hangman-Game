import random

# Hangman stages (ASCII art) with fixed backslashes
stages = [
    """
       +---+
       |   |
           |
           |
           |
           |
    =========
    """,
    """
       +---+
       |   |
       O   |
           |
           |
           |
    =========
    """,
    """
       +---+
       |   |
       O   |
       |   |
           |
           |
    =========
    """,
    """
       +---+
       |   |
       O   |
      /|   |
           |
           |
    =========
    """,
    """
       +---+
       |   |
       O   |
      /|\\  |
           |
           |
    =========
    """,
    """
       +---+
       |   |
       O   |
      /|\\  |
      /    |
           |
    =========
    """,
    """
       +---+
       |   |
       O   |
      /|\\  |
      / \\  |
           |
    =========
    """
]

# Word list
word_list = ["python", "hangman", "codealpha", "programming", "developer"]
chosen_word = random.choice(word_list)
word_display = ["_"] * len(chosen_word)
lives = len(stages) - 1

print("🎮 Welcome to Hangman Game!")
print("Word to guess: " + " ".join(word_display))

while lives > 0 and "_" in word_display:
    guess = input("Guess a letter: ").lower()

    if guess in word_display:
        print(f"You already guessed '{guess}'. Try again.")
        continue

    if guess in chosen_word:
        for i in range(len(chosen_word)):
            if chosen_word[i] == guess:
                word_display[i] = guess
        print("✅ Correct!")
    else:
        lives -= 1
        print(f"❌ Wrong! You lost a life. Lives left: {lives}")

    print(" ".join(word_display))
    print(stages[len(stages) - 1 - lives])

# Final result
if "_" not in word_display:
    print("🎉 Congratulations! You guessed the word:", chosen_word)
else:
    print("💀 Game Over! The word was:", chosen_word)
