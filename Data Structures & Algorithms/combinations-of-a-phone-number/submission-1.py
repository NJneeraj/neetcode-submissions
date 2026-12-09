class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        digitMap = {
            "2": "abc",
            "3": "def",
            "4": "ghi",
            "5": "jkl",
            "6": "mno",
            "7": "pqrs",
            "8": "tuv",
            "9": "wxyz",
        }
        res = []
        curr = []

        def dfs(i):
            if len(curr) == len(digits):
                res.append("".join(curr))
                return
            letters = digitMap.get(digits[i])
            for j in range(len(letters)):
                curr.append(letters[j])
                dfs(i + 1)
                curr.pop()
        if digits:
            dfs(0)
        return res
