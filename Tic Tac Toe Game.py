import random
def print_board(board):
    print("\n")
    print(f"{board[0]} | {board[1]} | {board[2]}")
    print("--+---+--")
    print(f"{board[3]} | {board[4]} | {board[5]}")
    print("--+---+--")
    print(f"{board[6]} | {board[7]} | {board[8]}")
    print("\n")
def check_winner(board, player):
    win_conditions = [
        [0,1,2], [3,4,5], [6,7,8],
        [0,3,6], [1,4,7], [2,5,8],
        [0,4,8], [2,4,6]
    ]
    return any(all(board[i] == player for i in condition) for condition in win_conditions)
def play_game():
    board = [" "] * 9
    user = "X"
    computer = "O"
    print("Welcome to Tic Tac Toe!")
    print_board(board)
    for turn in range(9):
        if turn % 2 == 0:
            while True:
                try:
                    move = int(input("Enter your move (1-9): ")) - 1
                    if move < 0 or move > 8 or board[move] != " ":
                        print("Invalid move,Try again.")
                    else:
                        board[move] = user
                        break
                except ValueError:
                    print("Please enter a number between 1 and 9:")
        else:
            move = random.choice([i for i in range(9) if board[i] == " "])
            board[move] = computer
            print(f"Computer chooses position {move+1}")
        print_board(board)
        if check_winner(board, user):
            print("🎉 You win!")
            return
        elif check_winner(board, computer):
            print("💻 Computer wins!")
            return
    print("It's a tie!")
play_game()
