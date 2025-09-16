#SnakeWaterGun

import random

def snake_water_gun():
    print("\n=== SNAKE–WATER–GUN ===")
    print("Welcome to Snake–Water–Gun!")
    print("How it works:")
    print("- Choose Snake, Water, or Gun.")
    print("- Snake drinks Water → Snake wins.")
    print("- Gun shoots Snake → Gun wins.")
    print("- Water douses Gun → Water wins.")
    print("- If both choose the same → It's a Tie.")
    print("Win = +15 points | Tie = +5 points | Lose = 0 points\n")

    choices = ["snake", "water", "gun"]

    player = ""
    while player not in choices:
        player = input("Choose (snake / water / gun): ").lower()

    computer = random.choice(choices)
    print(f"Computer chose: {computer}")

    if player == computer:
        print("🤝 It's a Tie! +5 points")
        return 5
    elif (player == "snake" and computer == "water") or \
         (player == "gun" and computer == "snake") or \
         (player == "water" and computer == "gun"):
        print("🎉 You Win! +15 points")
        return 15
    else:
        print("💀 You Lose! 0 points")
        return 0
    print("***********************")
    Arcade()
if __name__ == "__main__":
    snake_water_gun()
