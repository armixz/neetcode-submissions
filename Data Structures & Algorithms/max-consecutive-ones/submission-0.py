class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        count = []
        ncount = 0
        for i in range(len(nums)):
            if nums[i] == 1:
                ncount += 1
            else:
                ncount = 0
            count.append(ncount)
        return max(count)
        
