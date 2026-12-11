class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        lowest_price = prices[0]
        highest_profit = 0
        for i in range(len(prices)):
            if prices[i] < lowest_price:
                lowest_price = prices[i]
            if prices[i] - lowest_price > highest_profit:
                highest_profit = prices[i] - lowest_price  
        return highest_profit


