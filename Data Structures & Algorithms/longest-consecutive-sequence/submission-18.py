class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums = sorted(nums)
        
        if not nums:
            return 0
        
        # print(nums)
        count = 1
        max_count = 1
        for i in range(1, len(nums)):
            if nums[i] - nums[i-1] == 0:
                continue
            elif nums[i] - nums[i-1] == 1:
                count += 1
                # print(count)
                max_count = max(max_count, count)
            else:
                max_count = max(max_count, count)
                count = 1
        return max_count

            