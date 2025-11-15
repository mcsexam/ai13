def print_chessboard(chessboard):
    for row in chessboard:
        print(" ".join(row))

def is_safe(chessboard, row, col, n):
    # Check this row on left side
    for i in range(col):
        if chessboard[row][i] == 'Q':
            return False

    # Check upper-left diagonal
    for i, j in zip(range(row, -1, -1), range(col, -1, -1)):
        if chessboard[i][j] == 'Q':
            return False

    # Check lower-left diagonal
    for i, j in zip(range(row, n, 1), range(col, -1, -1)):
        if chessboard[i][j] == 'Q':
            return False

    return True

def solve_eight_queens(chessboard, col, n):
    if col >= n:
        return True

    for i in range(n):
        if is_safe(chessboard, i, col, n):
            chessboard[i][col] = 'Q'
            if solve_eight_queens(chessboard, col + 1, n):
                return True
            chessboard[i][col] = '.'

    return False

def main():
    n = 8
    chessboard = [['.' for _ in range(n)] for _ in range(n)]

    if solve_eight_queens(chessboard, 0, n):
        print("Solution to the Eight Queens Problem:")
        print_chessboard(chessboard)
    else:
        print("No solution found.")

if __name__ == '__main__':
    main()
