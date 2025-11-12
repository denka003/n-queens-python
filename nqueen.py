def solveNQueens(n):
    result = []
    board = [['.' for _ in range(n)] for _ in range(n)]

    def backtrack(row, columns, diag1, diag2):
        if row == n:
            result.append(["".join(r) for r in board])
            return

        for col in range(n):
            if col in columns or (row - col) in diag1 or (row + col) in diag2:
                continue

            board[row][col] = 'Q'
            columns.add(col)
            diag1.add(row - col)
            diag2.add(row + col)

            backtrack(row + 1, columns, diag1, diag2)

            board[row][col] = '.'
            columns.remove(col)
            diag1.remove(row - col)
            diag2.remove(row + col)

    backtrack(0, set(), set(), set())
    return result


if __name__ == "__main__":
    n = 4 
    solutions = solveNQueens(n)
    for index, sol in enumerate(solutions, start=1):
        print(f"Solution {index}:")
        for row in sol:
            print(row)
        print()
