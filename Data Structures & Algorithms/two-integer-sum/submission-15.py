class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        comp = {}

        for i, n in enumerate(nums):
            diff = target - n
            if diff in comp:
                return[comp[diff], i]
            else:
                comp[n] = int
            comp[n] = i