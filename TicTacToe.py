#TicTacToe

import random

def tic_tac_toe():
    print("\n=== TIC-TAC-TOE ===")
    print("Welcome to Tic-Tac-Toe!")
    print("How it works:")
    print("- The board is 3x3.")
    print("- You choose X or O.")
    print("- You and the computer take turns placing marks.")
    print("- First to get 3 in a row (row, column, diagonal) wins.")
    print("- If the board is full with no winner, it's a draw.")
    print("Win = +30 points | Draw = +10 points | Lose = 0 points\n")

    # Initialize board
    board = [" "] * 9

    def display_board():
        print(f"\n {board[0]} | {board[1]} | {board[2]}")
        print("---+---+---")
        print(f" {board[3]} | {board[4]} | {board[5]}")
        print("---+---+---")
        print(f" {board[6]} | {board[7]} | {board[8]}\n")

    def check_winner(symbol):
        win_conditions = [
            [0, 1, 2], [3, 4, 5], [6, 7, 8],  # rows
            [0, 3, 6], [1, 4, 7], [2, 5, 8],  # columns
            [0, 4, 8], [2, 4, 6]              # diagonals
        ]
        for condition in win_conditions:
            if board[condition[0]] == board[condition[1]] == board[condition[2]] == symbol:
                return True
        return False

    def board_full():
        return " " not in board

    # Player chooses symbol
    player = ""
    while player not in ["X", "O"]:
        player = input("Choose your symbol (X or O): ").upper()
    computer = "O" if player == "X" else "X"

    print(f"\nYou are {player}, Computer is {computer}. Let's start!")

    current_turn = "Player" if random.choice([True, False]) else "Computer"
    print(f"{current_turn} goes first!\n")

    # Game loop
    while True:
        display_board()

        if current_turn == "Player":
            move = -1
            while move not in range(9) or board[move] != " ":
                try:
                    move = int(input("Choose a position (0–8): "))
                except ValueError:
                    continue
            board[move] = player
            if check_winner(player):
                display_board()
                print("🎉 You win! +30 points!")
                return 30
            current_turn = "Computer"
        else:
            move = random.choice([i for i in range(9) if board[i] == " "])
            board[move] = computer
            print(f"Computer chose position {move}.")
            if check_winner(computer):
                display_board()
                print("💀 Computer wins! You get 0 points.")
                return 0
            current_turn = "Player"

        if board_full():
            display_board()
            print("🤝 It's a draw! +10 points!")
            return 10
    print("***********************")
    Arcade()
if __name__ == "__main__":
    tic_tac_toe()
