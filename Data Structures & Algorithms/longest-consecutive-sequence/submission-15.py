class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums = sorted(nums)

        count = 1
        maxCount = 1

        if not nums:
            return 0

        for i in range(1, len(nums)):
            if nums[i] - nums[i - 1] == 0:
                continue
            elif nums[i] - nums[i - 1] == 1:
                count += 1
                print(count)
                maxCount = max(maxCount, count)
            else:
                print(nums[i],"else:", count)
                maxCount = max(maxCount, count)
                count = 1
        return maxCount
