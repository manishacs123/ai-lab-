board = [" " for _ in range(9)]

def show_board():
    print(f"""
 {board[0]} | {board[1]} | {board[2]}
---+---+---
 {board[3]} | {board[4]} | {board[5]}
---+---+---
 {board[6]} | {board[7]} | {board[8]}
""")

def check_winner(symbol):
    wins = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8),
        (0, 3, 6), (1, 4, 7), (2, 5, 8),
        (0, 4, 8), (2, 4, 6)
    ]

    return any(
        board[a] == board[b] == board[c] == symbol
        for a, b, c in wins
    )

# Choose X or O
player1 = input("Player 1, choose X or O: ").upper()

while player1 not in ["X", "O"]:
    player1 = input("Please choose X or O: ").upper()

player2 = "O" if player1 == "X" else "X"

print(f"Player 1 = {player1}")
print(f"Player 2 = {player2}")

current_player = player1

for turn in range(9):
    show_board()

    position = int(input(f"Player {current_player}, choose 1-9: ")) - 1

    while position < 0 or position > 8 or board[position] != " ":
        print("Invalid position!")
        position = int(input(f"Player {current_player}, choose 1-9: ")) - 1

    board[position] = current_player

    if check_winner(current_player):
        show_board()
        print(f"🎉 Player {current_player} wins!")
        break

    current_player = player2 if current_player == player1 else player1

else:
    show_board()
    print("It's a draw!")
