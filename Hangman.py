#Hangman

import random

def hangman_game():
    print("\n=== HANGMAN ===")
    print("Welcome to Hangman!")
    print("How it works:")
    print("- I will choose a secret word.")
    print("- You have to guess the word one letter at a time.")
    print("- If the letter is in the word, it will be revealed.")
    print("- If the letter is wrong, you lose a life.")
    print("- The game ends when you guess the whole word or run out of lives.")
    print("Win = +25 points | Lose = 0 points\n")

    # word list
    words = ["python", "arcade", "hangman", "challenge", "programming", "mystery", "adventure","coding","book","story","crochet","game"]
    secret_word = random.choice(words)
    guessed = ["_"] * len(secret_word)
    guessed_letters = []
    lives = 6  # number of wrong attempts allowed

    # game loop
    while lives > 0 and "_" in guessed:
        print("Word: " + " ".join(guessed))
        print(f"Lives left: {lives}")
        print("Guessed letters: " + ", ".join(guessed_letters))
        
        guess = input("Enter a letter: ").lower()

        if len(guess) != 1 or not guess.isalpha():
            print("❌ Please enter a single alphabet letter.\n")
            continue

        if guess in guessed_letters:
            print("⚠️ You already guessed that letter.\n")
            continue

        guessed_letters.append(guess)

        if guess in secret_word:
            print("✅ Correct guess!\n")
            for i, letter in enumerate(secret_word):
                if letter == guess:
                    guessed[i] = guess
        else:
            print("❌ Wrong guess!\n")
            lives -= 1

    # results
    if "_" not in guessed:
        print("🎉 You guessed the word:", secret_word)
        print("You win +25 points!")
        return 25
    else:
        print("💀 You ran out of lives! The word was:", secret_word)
        print("You earn 0 points.")
        return 0
    print("***********************")
    Arcade()
if __name__ == "__main__":
    hangman_game()

