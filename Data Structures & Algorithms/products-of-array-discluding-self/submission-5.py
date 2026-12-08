class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        l = [1] * n

        pre = 1
        for i in range(n):
            l[i] = pre
            pre *= nums[i]

        pos = 1
        for i in range(n - 1, -1, -1):
            l[i] *= pos
            pos *= nums[i]

        return l



