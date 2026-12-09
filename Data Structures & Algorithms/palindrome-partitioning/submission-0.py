class Solution:
    def isPalindrome(self, s: str, i: int, j: int) -> bool:
        while i < j:
            if s[i] != s[j]:
                return False
            i, j = i + 1, j - 1
        return True

    def partition(self, s: str) -> List[List[str]]:
        res = []
        parts = []

        def dfs(i):
            if i >= len(s):
                res.append(parts[:])
                return
            for j in range(i, len(s)):
                if self.isPalindrome(s, i, j):
                    parts.append(s[i : j + 1])
                    dfs(j + 1)
                    parts.pop()

        dfs(0)
        return res
