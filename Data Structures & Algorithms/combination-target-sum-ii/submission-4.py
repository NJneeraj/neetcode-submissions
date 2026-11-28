class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        res = []
        path = []
        candidates.sort()

        # 1,2,2,4,5,6,9
        def dfs(rem, index):
            if rem == 0:
                res.append(path[:])
                return
            if rem < 0 or index >= len(candidates):
                return
            curr = candidates[index]
            path.append(curr)
            dfs(rem - curr, index + 1)
            path.pop()
            while index < len(candidates) - 1 and curr == candidates[index + 1]:
                index += 1
            dfs(rem, index + 1)

        dfs(target, 0)

        return res
