#WordScramble

import random

def word_scramble():
    print("\n=== WORD SCRAMBLE ===")
    print("Welcome to Word Scramble!")
    print("How it works:")
    print("- I will give you a scrambled word.")
    print("- You have to guess the correct word.")
    print("- You get unlimited attempts, but only the first correct guess gives points.")
    print("Correct = +20 points | Wrong = 0 points\n")

    words = {
        "python": "A popular programming language 🐍",
        "arcade": "What you are playing right now 🎮",
        "computer": "An electronic machine 💻",
        "pizza": "A cheesy favorite 🍕",
        "elephant": "The largest land animal 🐘",
        "school": "A place to study 📚"
    }

    word = random.choice(list(words.keys()))
    scrambled = "".join(random.sample(word, len(word)))

    print(f"Scrambled word: {scrambled}")
    print(f"Hint: {words[word]}")

    while True:
        guess = input("Your guess: ").lower()
        if guess == word:
            print("🎉 Correct! +20 points")
            return 20
        else:
            print("❌ Wrong guess! Try again.")
    print("***********************")
    Arcade()
if __name__ == "__main__":
    word_scramble()
