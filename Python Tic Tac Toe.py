import random  # For coin flip

# Function to print the current board
def print_board(board):
    print("\nCurrent board:")
    for row in board:
        print(" | ".join(row))
        print("-" * 9)

# Check for win (rows, columns, diagonals)
def check_win(board, symbol):
    for i in range(3):
        if all(cell == symbol for cell in board[i]):  # Check row
            return True
        if all(board[j][i] == symbol for j in range(3)):  # Check column
            return True
    if all(board[i][i] == symbol for i in range(3)):  # Diagonal TL ➡ BR
        return True
    if all(board[i][2 - i] == symbol for i in range(3)):  # Diagonal TR ➡ BL
        return True
    return False

# Check for tie
def is_full(board):
    return all(cell in ["X", "O"] for row in board for cell in row)

# Get player names and assign them X or O
def get_players():
    name1 = input("Enter name for Player 1: ")
    name2 = input("Enter name for Player 2: ")
    symbols = ["X", "O"]
    random.shuffle(symbols)  # Randomly assign X and O
    players = {
        symbols[0]: name1,
        symbols[1]: name2
    }
    print(f"\n{name1} is '{symbols[0]}' and {name2} is '{symbols[1]}'")
    return players

# Flip coin to decide who goes first
def flip_coin(players):
    starter_symbol = random.choice(["X", "O"])
    print(f"Flipping coin... {players[starter_symbol]} ({starter_symbol}) goes first!")
    return starter_symbol

# Main game function
def main():
    board = [["1", "2", "3"],
             ["4", "5", "6"],
             ["7", "8", "9"]]

    players = get_players()
    current_symbol = flip_coin(players)

    while True:
        print_board(board)
        name = players[current_symbol]
        move = input(f"{name} ({current_symbol}), choose a number (1-9): ")

        if not move.isdigit() or not (1 <= int(move) <= 9):
            print("Invalid input. Pick a number from 1 to 9.")
            continue

        move = int(move)
        row = (move - 1) // 3
        col = (move - 1) % 3

        if board[row][col] in ["X", "O"]:
            print("That spot's taken! Try another.")
            continue

        board[row][col] = current_symbol

        if check_win(board, current_symbol):
            print_board(board)
            print(f"{players[current_symbol]} ({current_symbol}) wins the game! GGs.")
            break

        if is_full(board):
            print_board(board)
            print("It's a tie! No winners, only bruised egos.")
            break

        # Switch to the other player
        current_symbol = "O" if current_symbol == "X" else "X"

# Run the game
if __name__ == "__main__":
    main()
