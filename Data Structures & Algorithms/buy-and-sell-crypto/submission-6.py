class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        
        left, right = 0, len(prices) - 1
        profit = []

        if len(prices) < 2:
            return 0

        for i in range(len(prices)):
            for j in range(i+1, len(prices)):
                profit.append(prices[i] - prices[j])
        
        if min(profit) > 0:
            return 0

        return abs(min(profit))
