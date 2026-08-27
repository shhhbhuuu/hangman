import random

# 5 predefined words
words = ["python", "java", "computer", "coding", "developer"]

# Select a random word
word = random.choice(words)

# Display underscores instead of letters
guessed_word = ["_"] * len(word)

# Keep track of guessed letters
guessed_letters = []

# Game settings
wrong_guesses = 0
max_wrong_guesses = 6

print("\n===== HANGMAN GAME =====")

while wrong_guesses < max_wrong_guesses:

    print("\nWord:", " ".join(guessed_word))
    print("Wrong guesses:", wrong_guesses, "/", max_wrong_guesses)

    guess = input("Guess a letter: ").lower().strip()

    # Validate input
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter ONE letter only.")
        continue

    # Check if already guessed
    if guess in guessed_letters:
        print("You already guessed that letter.")
        continue

    guessed_letters.append(guess)

    # Correct guess
    if guess in word:
        print("Correct!")

        for i in range(len(word)):
            if word[i] == guess:
                guessed_word[i] = guess

    # Incorrect guess
    else:
        wrong_guesses += 1
        print("Wrong guess!")

    # Check win
    if "_" not in guessed_word:
        print("\n🎉 Congratulations!")
        print("You guessed the word:", word)
        break

# Check loss
if "_" in guessed_word:
    print("\n💀 Game Over!")
    print("The word was:", word)

print("\nThanks for playing!")