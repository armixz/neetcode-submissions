class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0
        sortedNums = sorted(list(set(nums)))
        count = 1
        maxCount = 1
        n = len(sortedNums)
        for i in range(1, n):
            if sortedNums[i] - sortedNums[i-1] == 1:
                count += 1
                maxCount = max(maxCount, count)
            else:
                count = 1

        return maxCount