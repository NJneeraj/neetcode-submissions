class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []
        path = []

        def dfs(rem, index):
            if index == len(nums) or rem < 0:
                return
            if rem == 0:
                res.append(path.copy())
                return
            curr = nums[index]
            path.append(curr)
            dfs(rem - curr, index)
            path.pop()
            dfs(rem, index + 1)
        dfs(target,0)
        return res
