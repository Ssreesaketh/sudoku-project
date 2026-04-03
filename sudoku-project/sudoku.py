import random
import time
import os
from typing import List

def print_board(board):
    print("\n    " + " ".join(str(i) for i in range(1, 10)))
    print("   " + "-" * 21)
    for i in range(9):
        if i % 3 == 0 and i != 0:
            print("   " + "-" * 21)
        print(f"{i+1} |", end=" ")
        for j in range(9):
            if j % 3 == 0 and j != 0:
                print("|", end=" ")
            print(board[i][j], end=" ")
        print()
    print()

def is_safe_move(board, row, col, num):
    num = str(num)

    if num in board[row]:
        return False

    for i in range(9):
        if board[i][col] == num:
            return False

    start_row, start_col = 3*(row//3), 3*(col//3)
    for i in range(3):
        for j in range(3):
            if board[start_row+i][start_col+j] == num:
                return False

    return True

def is_valid_board(board):
    for i in range(9):
        seen = set()
        for j in range(9):
            val = board[i][j]
            if val != ".":
                if val in seen:
                    return False
                seen.add(val)

    for j in range(9):
        seen = set()
        for i in range(9):
            val = board[i][j]
            if val != ".":
                if val in seen:
                    return False
                seen.add(val)

    for r in range(0, 9, 3):
        for c in range(0, 9, 3):
            seen = set()
            for i in range(3):
                for j in range(3):
                    val = board[r+i][c+j]
                    if val != ".":
                        if val in seen:
                            return False
                        seen.add(val)

    return True

def find_empty(board):
    for i in range(9):
        for j in range(9):
            if board[i][j] == ".":
                return i, j
    return None

def solve_sudoku(board):
    empty = find_empty(board)
    if not empty:
        return True

    row, col = empty

    for num in map(str, range(1, 10)):
        if is_safe_move(board, row, col, num):
            board[row][col] = num

            if solve_sudoku(board):
                return True

            board[row][col] = "."

    return False

base_board = [
    ["5","3","4","6","7","8","9","1","2"],
    ["6","7","2","1","9","5","3","4","8"],
    ["1","9","8","3","4","2","5","6","7"],
    ["8","5","9","7","6","1","4","2","3"],
    ["4","2","6","8","5","3","7","9","1"],
    ["7","1","3","9","2","4","8","5","6"],
    ["9","6","1","5","3","7","2","8","4"],
    ["2","8","7","4","1","9","6","3","5"],
    ["3","4","5","2","8","6","1","7","9"]
]

def shuffle_board(board):
    board = [row[:] for row in board]

    for i in range(0, 9, 3):
        block = board[i:i+3]
        random.shuffle(block)
        board[i:i+3] = block

    for _ in range(10):
        c1, c2 = random.randint(0,8), random.randint(0,8)
        for row in board:
            row[c1], row[c2] = row[c2], row[c1]

    return board

def remove_cells(board, difficulty):
    board = [row[:] for row in board]

    if difficulty == "easy":
        remove = 30
    elif difficulty == "medium":
        remove = 40
    else:
        remove = 50

    while remove > 0:
        i = random.randint(0,8)
        j = random.randint(0,8)
        if board[i][j] != ".":
            board[i][j] = "."
            remove -= 1

    return board

def generate_puzzle(difficulty):
    while True:
        board = shuffle_board(base_board)
        puzzle = remove_cells(board, difficulty)

        test_board = [row[:] for row in puzzle]

        if is_valid_board(puzzle) and solve_sudoku(test_board):
            return puzzle

def play_game(board):
    start_time = time.time()

    while True:
        os.system('cls' if os.name == 'nt' else 'clear')
        elapsed = round(time.time() - start_time, 2)
        print(f"Time: {elapsed} sec")
        print_board(board)

        user = input("Enter (row col value) OR 'q' to quit: ")

        if user.lower() == "q":
            break

        try:
            i, j, x = user.split()
            i, j = int(i) - 1, int(j) - 1

            if not (0 <= i < 9 and 0 <= j < 9):
                print("Enter values between 1 and 9!")
                time.sleep(1)
                continue

            if not x.isdigit() or not (1 <= int(x) <= 9):
                print("Enter a number between 1 and 9!")
                time.sleep(1)
                continue

            if board[i][j] != ".":
                print("Cell already filled!")
                time.sleep(1)
                continue

            if not is_safe_move(board, i, j, x):
                print("Invalid move!")
                time.sleep(1)
            else:
                board[i][j] = x
                print("Move accepted!")
                time.sleep(0.5)

        except:
            print("Invalid input format!")
            time.sleep(1)

    end_time = time.time()
    print(f"\nTotal Time: {round(end_time - start_time, 2)} seconds")

def menu():
    while True:
        print("\n--- Sudoku Menu ---")
        print("1. Easy")
        print("2. Medium")
        print("3. Hard")
        print("4. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            play_game(generate_puzzle("easy"))
        elif choice == "2":
            play_game(generate_puzzle("medium"))
        elif choice == "3":
            play_game(generate_puzzle("hard"))
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice!")

menu()