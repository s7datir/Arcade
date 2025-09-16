#DiceRoll

import random

def dice_roll_game():
    print("=== Welcome to Dice Roll ===")
    print("\nRules:")
    print("- You and the computer will each roll a dice (1–6).")
    print("- The higher number wins the round.")
    print("- If both numbers are the same, it’s a tie.")
    print("\nPoints:")
    print("- Win = +10 points")
    print("- Tie = +5 points")
    print("- Lose = +0 points\n")

    points = 0
    rounds = 3  # Best of 3 rounds (you can change this)

    for i in range(rounds):
        input(f"Round {i+1}: Press Enter to roll your dice... ")
        player_roll = random.randint(1, 6)
        computer_roll = random.randint(1, 6)

        print(f"You rolled: {player_roll}")
        print(f"Computer rolled: {computer_roll}")

        if player_roll > computer_roll:
            print("🎉 You win this round! +10 points")
            points += 10
        elif player_roll < computer_roll:
            print("❌ Computer wins this round! +0 points")
        else:
            print("🤝 It's a tie! +5 points")
            points += 5

        print("-" * 30)

    print(f"\nGame over! You earned {points} points.")
    return points
    print("***********************")
    Arcade()

if __name__ == "__main__":
    dice_roll()


