#GuessingGame


import random

def number_guess_game():
    print("=== Welcome to Number Guess ===")
    print("\nRules:")
    print("- The computer will pick a secret number between 1 and 20.")
    print("- You have 3 chances to guess it correctly.")
    print("- After each wrong guess, you’ll be told if the secret number is higher or lower.")
    print("\nPoints:")
    print("- Correct Guess = +20 points")
    print("- Wrong after 3 tries = +0 points\n")

    secret_number = random.randint(1, 20)
    attempts = 3
    points = 0

    for i in range(attempts):
        guess = int(input(f"Attempt {i+1}/{attempts} - Enter your guess (1-20): "))
        
        if guess == secret_number:
            print(f"🎉 Correct! The secret number was {secret_number}.")
            points = 20
            break
        elif guess < secret_number:
            print("Too low! Try a higher number.")
        else:
            print("Too high! Try a lower number.")

    if points == 0:
        print(f"❌ Out of tries! The secret number was {secret_number}. Better luck next time!")

    print(f"\nYou earned {points} points.")
    return points
    print("***********************")
    Arcade()
if __name__ == "__main__":
    number_guess_game()

