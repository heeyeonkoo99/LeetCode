class Solution:
    def maxArea(self, height: list[int]) -> int:
        l,r=0,len(height)-1
        maximum=0

        while l<r:
            temp=(r-l)*min(height[r],height[l])
            if height[l]<height[r]:
                l+=1
            else:
                r-=1
            maximum=max(maximum,temp)
        return maximum