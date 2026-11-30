from collections import Counter
class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        a=Counter(nums)

        for i,v in a:
            if v>=len(nums)//2:
                return i

