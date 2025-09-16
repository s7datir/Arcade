#RockPaperScissor

import random

def rock_paper_scissors_game():
    print("=== Welcome to Rock–Paper–Scissors ===")
    print("\nRules:")
    print("- Rock beats Scissors, Scissors beats Paper, Paper beats Rock.")
    print("- If both choose the same, it’s a tie.")
    print("\nPoints:")
    print("- Win = +15 points")
    print("- Tie = +5 points")
    print("- Lose = +0 points\n")

    choices = ["rock", "paper", "scissors"]
    rounds = 3  # Best of 3 rounds (change if you want)
    points = 0

    for i in range(rounds):
        print(f"\nRound {i+1}:")
        player_choice = input("Enter Rock, Paper, or Scissors: ").lower()

        if player_choice not in choices:
            print("Invalid choice! You lose this round. +0 points.")
            continue

        computer_choice = random.choice(choices)
        print(f"You chose: {player_choice}")
        print(f"Computer chose: {computer_choice}")

        # Decide winner
        if player_choice == computer_choice:
            print("🤝 It's a tie! +5 points")
            points += 5
        elif (player_choice == "rock" and computer_choice == "scissors") or \
             (player_choice == "scissors" and computer_choice == "paper") or \
             (player_choice == "paper" and computer_choice == "rock"):
            print("🎉 You win this round! +15 points")
            points += 15
        else:
            print("❌ Computer wins this round! +0 points")

        print("-" * 30)

    print(f"\nGame over! You earned {points} points.")
    return points
    print("***********************")
    Arcade()
if __name__ == "__main__":
    rock_paper_scissors()
