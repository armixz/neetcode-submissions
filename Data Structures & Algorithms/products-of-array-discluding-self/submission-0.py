class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)

        # Step 1: Build prefix products
        # prefix[i] = product of all elements to the LEFT of i
        prefix = [1] * n
        for i in range(1, n):
            prefix[i] = prefix[i-1] * nums[i-1]

        # Step 2: Build suffix products
        # suffix[i] = product of all elements to the RIGHT of i
        suffix = [1] * n
        for i in range(n-2, -1, -1):
            suffix[i] = suffix[i+1] * nums[i+1]

        # Step 3: Multiply prefix × suffix at each position
        result = [prefix[i] * suffix[i] for i in range(n)]
        return result