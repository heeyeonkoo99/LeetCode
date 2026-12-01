class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:

        d={}
        for i,v in enumerate(numbers):
            if target-v in d:
                return [d[target-v],i+1]
            else:
                d[v]=i+1
        return -1
        