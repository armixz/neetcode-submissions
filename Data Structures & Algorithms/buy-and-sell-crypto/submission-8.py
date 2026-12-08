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

        # left = 0
        # right = 1

        # profit = 0
        # maxProfit = 0

        # while right < len(prices):
        #     if prices[left] < prices[right]:
        #         profit = prices[right] - prices[left]
        #         maxProfit = max(maxProfit, profit)
        #     else:
        #         left = right
        #     right += 1
        # return maxProfit
            
