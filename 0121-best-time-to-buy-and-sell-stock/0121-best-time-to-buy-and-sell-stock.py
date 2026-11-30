class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        minp = float("inf")
        maxp = 0

        for i in range(len(prices)):
            minp = min(minp,prices[i])
            maxp = max(maxp, prices[i] - minp)

        return maxp