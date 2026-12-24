# Name: Rambha Mehta
# ERP No.: 11122
# Unit No.: 2

# Experiment 11: Tic-Tac-Toe (simple computer agent)
# Enter positions 0 to 8. The computer takes the first free position.

board = [" "] * 9
wins = [(0,1,2),(3,4,5),(6,7,8),(0,3,6),
        (1,4,7),(2,5,8),(0,4,8),(2,4,6)]

def winner(mark):
    return any(all(board[i] == mark for i in line) for line in wins)

def show():
    for i in range(0, 9, 3):
        print("|".join(board[i:i+3]))
        if i < 6:
            print("-" * 5)

while " " in board:
    show()
    try:
        pos = int(input("Your move (0-8): "))
        if pos not in range(9) or board[pos] != " ":
            print("Invalid position, try again.")
            continue
    except ValueError:
        print("Enter a number from 0 to 8.")
        continue

    board[pos] = "X"
    if winner("X"):
        show(); print("You win!"); break
    if " " not in board:
        show(); print("Draw!"); break

    # Basic adversarial heuristic: win if possible, block the player, else first free cell.
    move = None
    for mark in ("O", "X"):
        for i in range(9):
            if board[i] == " ":
                board[i] = mark
                if winner(mark):
                    move = i
                    board[i] = " "
                    break
                board[i] = " "
            if move is not None:
                break
        if move is not None:
            break

    if move is None:
        move = next(i for i in range(9) if board[i] == " ")
    board[move] = "O"
    if winner("O"):
        show(); print("Computer wins!"); break
else:
    show(); print("Draw!")
