class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit = 0
        max_profit = 0
        min_price = 100
        for n in prices:
            if n < min_price:
                min_price = n
            else:
                profit = n - min_price
                if profit > max_profit:
                    max_profit = profit

        return max_profit
