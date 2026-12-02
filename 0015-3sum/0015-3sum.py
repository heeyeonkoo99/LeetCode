class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:

        nums.sort()
        res=[]
        for i in range(len(nums)-2):
            if i>0 and nums[i]==nums[i-1]:
                continue
            l,r=i+1,len(nums)-1
            while l<r:
                temp=nums[l]+nums[i]+nums[r]
                if temp==0:
                    res.append([nums[l],nums[i],nums[r]])
                    while l<r and nums[l]==nums[l+1]:
                        l+=1
                    while l<r and nums[r]==nums[r-1]:
                        r-=1
                    l+=1
                    r-=1
                elif temp<0:
                    l+=1
                else:
                    r-=1
        return res
                


        