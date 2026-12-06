class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        results = []

        def backtrack(path, opened, closed):
            if len(path) == 2 * n:
                if opened != closed:
                    return
                results.append(path[:])
                return
            if opened == n:
                backtrack(path + ")", opened, closed + 1)
            elif opened - closed == 0:
                backtrack(path + "(", opened + 1, closed)
            else:
                backtrack(path + "(", opened + 1, closed)
                backtrack(path + ")", opened, closed + 1)

        backtrack("", 0, 0)

        return results
