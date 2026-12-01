class Solution:
    def maxArea(self, height: list[int]) -> int:

        left,right=0,len(height)-1
        maximum=0
        while left<right:
            temp=(right-left)*min(height[left],height[right])
            if height[left]<height[right]:
                left+=1
            else:
                right-=1
            maximum=max(maximum,temp)
        return maximum
            
        