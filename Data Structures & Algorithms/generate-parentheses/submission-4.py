class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        results = []

        def backtrack(path, opened, closed):
            if len(path) == 2 * n:
                results.append("".join(path))
                return
            if opened < n:
                path.append("(")
                backtrack(path, opened + 1, closed)
                path.pop()
            if closed < opened:
                path.append(")")
                backtrack(path, opened, closed + 1)
                path.pop()

        backtrack([], 0, 0)

        return results
