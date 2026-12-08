class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numsSet = set(nums)
        numsSetSorted = sorted(numsSet)
        maxCount = 1
        count = 1
        
        if len(nums) == 0:
            return 0
        
        for i in range(1, len(numsSetSorted)):
            if numsSetSorted[i] - numsSetSorted[i-1] == 1:
                count += 1
                maxCount = max(maxCount, count)
            else:
                count = 1
                
        return maxCount