
class Solution(object):
    def isValidSudoku(self, board):
        # 1. Row check
        for i in range(len(board)):
            outcome = board[i]
            for j in range(len(outcome)):
                for k in range(j + 1, len(outcome)):
                    if outcome[j] != "." and outcome[j] == outcome[k]:
                        return False

        # 2. Column check
        for col in range(len(board[0])):
            outcome = [board[row][col] for row in range(len(board))]
            for j in range(len(outcome)):
                for k in range(j + 1, len(outcome)):
                    if outcome[j] != "." and outcome[j] == outcome[k]:
                        return False

        # 3. 3x3 Box check
        for box_row in range(0, 9, 3):
            for box_col in range(0, 9, 3):
                outcome = [
                    board[r][c]
                    for r in range(box_row, box_row + 3)
                    for c in range(box_col, box_col + 3)
                ]
                for j in range(len(outcome)):
                    for k in range(j + 1, len(outcome)):
                        if outcome[j] != "." and outcome[j] == outcome[k]:
                            return False

        return True