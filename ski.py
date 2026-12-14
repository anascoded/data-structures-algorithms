# Final Exam - Problem 1
# Name: Anas S.
# Course: CS526 - Data Structures and Algorithms
# Date: 2026-12-14

import sys

# Read input from a file
def read_input():
    if len(sys.argv) > 1:
        with open(sys.argv[1], "r") as f:
            data = f.read().split()
    else:
        data = sys.stdin.read().split()
    return data

# Compute the longest ski run in a grid of altitudes
def longest_ski_run(m, n, grid):
    if m == 0 or n == 0:
        return 0

    # sorting by altitude gives a valid reverse topological order.
    cells = []
    for r in range(m):
        for c in range(n):
            cells.append((grid[r][c], r, c))

    cells.sort(key=lambda item: item[0])

    # dp[r][c] stores the maximum number of steps starting at (r, c)
    dp = [[0] * n for _ in range(m)]
    directions = [
        (-1, -1), (-1, 0), (-1, 1),
        (0, -1),           (0, 1),
        (1, -1),  (1, 0),  (1, 1),
    ]

    best = 0
    for alt, r, c in cells:
        max_next = 0
        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            if 0 <= nr < m and 0 <= nc < n and grid[nr][nc] < alt:
                if dp[nr][nc] + 1 > max_next:
                    max_next = dp[nr][nc] + 1
        dp[r][c] = max_next
        if max_next > best:
            best = max_next

    return best

# Main function to read input and compute the longest ski run
def main():
    tokens = read_input()
    if not tokens:
        return

    m = int(tokens[0])
    n = int(tokens[1])
    grid = []
    idx = 2
    for _ in range(m):
        row = [int(tokens[idx + c]) for c in range(n)]
        grid.append(row)
        idx += n

    # Compute and print the length of the longest ski run
    result = longest_ski_run(m, n, grid)
    print(result)

# Entry point for the script
if __name__ == "__main__":
    main()