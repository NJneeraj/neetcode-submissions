class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res = []
        used = set()
        curr = []
        def backtrack():
            if len(curr) == len(nums):
                res.append(curr[:])
                return
            for i in range(len(nums)):
                num = nums[i]
                if num in used:
                    continue
                used.add(num)
                curr.append(num)
                backtrack()
                curr.pop()
                used.remove(num)

        backtrack()
        return res
