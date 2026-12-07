class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        ROW, COL = len(board), len(board[0])

        def search(r, c, i):
            if i == len(word):
                return True
            if (
                r < 0
                or c < 0
                or r == ROW
                or c == COL
                or word[i] != board[r][c]
                or board[r][c] == "#"
            ):
                return False
            char = board[r][c]
            board[r][c] = "#"
            res = (
                search(r + 1, c, i + 1)
                or search(r - 1, c, i + 1)
                or search(r, c + 1, i + 1)
                or search(r, c - 1, i + 1)
            )
            board[r][c] = char

            return res

        for i in range(ROW):
            for j in range(COL):
                if search(i, j, 0):
                    return True
        return False
