"""
Tri-Tac-Battle (3-player Tic-Tac-Toe)

- Players: X, O, T
- Board: 4x4
- Win condition: 3 in a row
"""

from __future__ import annotations

from typing import Optional


BOARD_SIZE = 4
CELLS = BOARD_SIZE * BOARD_SIZE
PLAYERS = ["X", "O", "T"]

WIN_COMBOS = [
    # Rows (3-in-a-row windows)
    [0, 1, 2],
    [1, 2, 3],
    [4, 5, 6],
    [5, 6, 7],
    [8, 9, 10],
    [9, 10, 11],
    [12, 13, 14],
    [13, 14, 15],
    # Columns (3-in-a-row windows)
    [0, 4, 8],
    [4, 8, 12],
    [1, 5, 9],
    [5, 9, 13],
    [2, 6, 10],
    [6, 10, 14],
    [3, 7, 11],
    [7, 11, 15],
    # Diagonals (3-in-a-row windows)
    [0, 5, 10],
    [5, 10, 15],
    [3, 6, 9],
    [6, 9, 12],
]


def print_board(board: list[str]) -> None:
    for r in range(0, CELLS, BOARD_SIZE):
        row = board[r : r + BOARD_SIZE]
        print(" | ".join(cell if cell != " " else "." for cell in row))
        if r < CELLS - BOARD_SIZE:
            print("-" * (BOARD_SIZE * 4 - 3))


def check_winner(board: list[str]) -> Optional[str]:
    for a, b, c in WIN_COMBOS:
        if board[a] == board[b] == board[c] != " ":
            return board[a]
    return None


def reset_board() -> list[str]:
    return [" "] * CELLS


def board_full(board: list[str]) -> bool:
    return all(cell != " " for cell in board)


def main() -> None:
    board = reset_board()
    current = 0
    score = {p: 0 for p in PLAYERS}

    while True:
        print("\nScores:")
        print(f"X: {score['X']}  O: {score['O']}  T: {score['T']}")

        print()
        print_board(board)
        print()

        player = PLAYERS[current]

        raw = input(f"Player {player} choose position (0-15) or 'q' to quit: ").strip()
        if raw.lower() in {"q", "quit", "exit"}:
            break

        try:
            move = int(raw)
        except ValueError:
            print("Please enter a number from 0 to 15.")
            continue

        if move < 0 or move >= CELLS or board[move] != " ":
            print("Invalid move.")
            continue

        board[move] = player

        winner = check_winner(board)
        if winner:
            print()
            print_board(board)
            print(f"\nPlayer {winner} wins!")
            score[winner] += 10
            board = reset_board()
            current = 0
            continue

        if board_full(board):
            print("\nDraw! Board reset.")
            board = reset_board()
            current = 0
            continue

        current = (current + 1) % len(PLAYERS)


if __name__ == "__main__":
    main()

