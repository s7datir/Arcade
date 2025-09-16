#CoinToss

import random
import time

def coin_toss():
    print("\n=== COIN TOSS ===")
    print("Welcome to Coin Toss!")
    print("How it works:")
    print("- Choose Heads or Tails.")
    print("- I will flip a virtual coin.")
    print("- If your choice matches the result, you win!")
    print("Win = +10 points | Lose = 0 points\n")

    choices = ["heads", "tails"]
    player = ""

    while player not in choices:
        player = input("Choose Heads or Tails: ").lower()

    print("Flipping the coin...")
    time.sleep(2)  # small suspense effect
    result = random.choice(choices)
    print(f"The coin landed on: {result.capitalize()}")

    if player == result:
        print("🎉 You win! +10 points")
        return 10
    else:
        print("💀 You lose! 0 points")
        return 0
    print("***********************")
    Arcade()

if __name__ == "__main__":
    coin_toss()

