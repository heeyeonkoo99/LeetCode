class Solution:
    def hIndex(self, citations: list[int]) -> int:
        citations.sort(reverse=True)

        for i,v in enumerate(citations):
            if i+1>=v:
                return i+1
        