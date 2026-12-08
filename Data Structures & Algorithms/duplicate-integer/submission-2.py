class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        hashSetNums = set(nums)
        if len(nums) == len(hashSetNums):
            return False
        else:
            return True
