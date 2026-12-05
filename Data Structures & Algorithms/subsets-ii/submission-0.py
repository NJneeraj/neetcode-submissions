class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        results = []
        nums.sort()

        def backtrack(curr, index):
            if index >= len(nums):
                results.append(curr[:])
                return
            num = nums[index]
            curr.append(num)
            backtrack(curr, index + 1)
            curr.pop()
            
            while index < len(nums) - 1 and num == nums[index + 1]:
                index += 1
            backtrack(curr, index + 1)

        backtrack([], 0)
        return results
