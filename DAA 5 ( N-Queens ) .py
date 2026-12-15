# N-Queens Problem using Backtracking

n = int(input("Enter value of N: "))

# Create an empty chessboard
board = [[0] * n for i in range(n)]


# Check whether queen can be placed safely
def safe(row, col):

    # Check same column
    for i in range(row):
        if board[i][col] == 1:
            return False

    # Check upper left diagonal
    i, j = row - 1, col - 1
    while i >= 0 and j >= 0:
        if board[i][j] == 1:
            return False
        i -= 1
        j -= 1

    # Check upper right diagonal
    i, j = row - 1, col + 1
    while i >= 0 and j < n:
        if board[i][j] == 1:
            return False
        i -= 1
        j += 1

    return True


# Function to place queens using backtracking
def solve(row):

    # If all queens are placed, return True
    if row == n:
        return True

    # Try every column in the current row
    for col in range(n):

        if safe(row, col):

            # Place queen
            board[row][col] = 1

            # Move to the next row
            if solve(row + 1):
                return True

            # If not possible, remove queen (Backtracking)
            board[row][col] = 0

    return False


# Start placing queens from first row
if solve(0):

    print("\nN-Queens Solution:")

    # Display the chessboard
    for row in board:
        print(row)

else:
    print("No solution exists.")


# Complexity Analysis
print("\nTime Complexity: O(N!)")
print("Space Complexity: O(N^2)")
