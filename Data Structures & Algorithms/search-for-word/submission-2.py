class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        ROW, COL = len(board), len(board[0])
        used = set()

        def search(row, col, i):
            if board[row][col] != word[i] or (row, col) in used:
                return False
            used.add((row, col))
            if i == len(word) - 1:
                return True
            res = (
                (row < ROW - 1 and search(row + 1, col, i + 1))
                or (row > 0 and search(row - 1, col, i + 1))
                or (col < COL - 1 and search(row, col + 1, i + 1))
                or (col > 0 and search(row, col - 1, i + 1))
            )
            used.remove((row,col))
            return res

        for i in range(ROW):
            for j in range(COL):
                if search(i, j, 0):
                    return True
        return False
