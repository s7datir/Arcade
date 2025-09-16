#Arcade
points = 0  

def Arcade():
    import datetime
    global points
    x = datetime.datetime.now()
    print("\n", x)
    l = [
        "1. Dice Roll", "2. Number Guess", "3. Rock–Paper–Scissors", 
        "4. Hangman", "5. Tic-Tac-Toe", "6. Snake-Water-Gun", 
        "7. Math Challenge", "8. Word Scramble", "9. Trivia Quiz", 
        "10. Coin Toss", "11. Prize Shop", "12. View My Points", "13. Exit"
    ]
    
    print("\n=== WELCOME TO THE ARCADE ===")
    print("The menu is as follows:")
    for i in l:
        print(i)
    a = int(input("\nPlease enter the number as per what you wanna perform: "))

    if a == 1:
        import DiceRoll
        points += DiceRoll.dice_roll_game()
        print("***********************")
        Arcade()

    elif a == 2:
        import GuessingGame
        points += GuessingGame.number_guess_game()
        print("***********************")
        Arcade()

    elif a == 3:
        import RockPaperScissor
        points += RockPaperScissor.rock_paper_scissors_game()
        print("***********************")
        Arcade()

    elif a == 4:
        import Hangman
        points += Hangman.hangman_game()
        print("***********************")
        Arcade()

    elif a == 5:
        import TicTacToe
        points += TicTacToe.tic_tac_toe()
        print("***********************")
        Arcade()

    elif a == 6:
        import SnakeWaterGun
        points += SnakeWaterGun.snake_water_gun()
        print("***********************")
        Arcade()

    elif a == 7:
        import MathChallenge
        points += MathChallenge.math_challenge()
        print("***********************")
        Arcade()

    elif a == 8:
        import WordScramble
        points += WordScramble.word_scramble()
        print("***********************")
        Arcade()

    elif a == 9:
        import TriviaQuiz
        points += TriviaQuiz.trivia_quiz()
        print("***********************")
        Arcade()

    elif a == 10:
        import CoinToss
        points += CoinToss.coin_toss()
        print("***********************")
        Arcade()

    elif a == 11:
        import PrizeShop
        points = PrizeShop.prize_shop(points)
        print("***********************")
        Arcade()


    elif a == 12:
        print(f"\n🎟️ You currently have {points} points!\n")
        Arcade()

    elif a == 13:
        print("\nThanks for playing at the Arcade! Goodbye 👋")
        exit()

    else:
        print("Invalid choice! Try again.\n")
        Arcade()


Arcade()
