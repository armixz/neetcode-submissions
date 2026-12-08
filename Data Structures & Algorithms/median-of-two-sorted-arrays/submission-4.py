class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:

        nums = []

        for num1 in nums1:
            nums.append(num1)
        
        for num2 in nums2:
            nums.append(num2)

        nums.sort()
        
        mid = (len(nums) - 1) // 2
        print(nums)
        print(mid)
        
        if len(nums) % 2 == 0:
            return(nums[mid] + nums[mid + 1]) / 2
        else:
            return(nums[mid])
            
