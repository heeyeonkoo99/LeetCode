class Solution:
    def summaryRanges(self, nums: list[int]) -> list[str]:
        res=[]
        n=len(nums)

        i=0
        j=i

        while j!=n:
            while j<n-1 and nums[j]+1==nums[j+1]:
                j+=1
            start=nums[i]
            end=nums[j]
            if start==end:
                res.append(f"{start}")
            else:
                res.append(f"{start}->{end}")
            i=j+1
            j=i
        return res


        