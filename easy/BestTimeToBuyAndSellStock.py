class Solution:
    # for max profit, buying price needs to be the minimum.
    # since we are deciding to sell the stock in futute , we can do a linear scan of the array from left to right,
    # conisedering the first encountered best buy price and the next best price for the problem as the sell price.

    # while linear scan we are checking two things: minimum buying price and max profit
    # therefore two variables to keep track of the two.

    def maxProfit(self, prices: List[int]) -> int:
        current_min_buying_price = float("inf") #need to find the minimum buying price when traversiung the array. set it to max
        max_profit = 0 #to find the current max profit when traversing the array.

        for price in prices:
            if price < current_min_buying_price:
                current_min_buying_price = price
            
            curr_profit = price - current_min_buying_price #calculate the current profit for the current price and current minimum buying price

            if curr_profit > max_profit:
                max_profit = curr_profit
        return max_profit
        
