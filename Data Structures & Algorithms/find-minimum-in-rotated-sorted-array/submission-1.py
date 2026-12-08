class Solution:
    def findMin(self, nums: List[int]) -> int:
        pivot = nums[0]
        for i in range(1, len(nums)):
            if nums[i] < nums[i - 1]:
                pivot = nums[i]
        
        return pivot

