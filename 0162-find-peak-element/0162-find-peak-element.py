class Solution:
    def findPeakElement(self, nums: list[int]) -> int:
        l,r=0,len(nums)-1

        while l<r:
            mid=(l+r)//2
            if nums[mid]<nums[mid+1]:
                l+=1
        
        return l