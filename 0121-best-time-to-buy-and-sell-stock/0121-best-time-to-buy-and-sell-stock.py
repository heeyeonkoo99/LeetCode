class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        
        minimum=prices[0]
        maximum=0
        for i in range(1,len(prices)):
            if prices[i]<minimum:
                minimum=prices[i]
            maximum=max(maximum,prices[i]-minimum)
        return maximum 