class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0
        nums = sorted(nums)
        c = 1
        max_c = 1
        for i in range(1, len(nums)):
            if nums[i] == nums[i-1]:
                continue
            elif nums[i] == nums[i-1] + 1:
                c = c + 1
                max_c = max(c, max_c)
            else:
                max_c = max(c, max_c)
                c = 1
        return max_c
