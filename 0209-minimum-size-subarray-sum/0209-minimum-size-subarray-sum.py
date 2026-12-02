class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
   
        left=0
        temp=0
        length=float("inf")
        for right in range(len(nums)):
            temp+=nums[right]
            while temp>=target:
                length=min(length,right-left+1)
                temp-=nums[right]
                left+=1
        return length if length!=float("inf") else 0

        