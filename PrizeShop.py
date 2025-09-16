#PrizeShop

def prize_shop(points):
    print("\n=== PRIZE SHOP ===")
    print("Welcome to the Prize Shop!")
    print("Spend your points on awesome prizes.\n")

    prizes = {
        "1": ("Candy", 20),
        "2": ("Toy Car", 50),
        "3": ("Stuffed Animal", 80),
        "4": ("Headphones", 120),
        "5": ("Mystery Box", 200)
    }

    for key, (item, cost) in prizes.items():
        print(f"{key}. {item} - {cost} points")
    print("6. Exit Shop")

    choice = input("\nChoose an item number: ")

    if choice in prizes:
        item, cost = prizes[choice]
        if points >= cost:
            points -= cost
            print(f"\n🎉 Congrats! You bought {item} for {cost} points.")
            print(f"Remaining Points: {points}")
        else:
            print("\n❌ Not enough points! Play more games to earn points.")
    else:
        print("\nLeaving the shop...")

    return points
