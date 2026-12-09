class Solution:
    def maxProfit(self, prices: List[int]) -> int:

        l,r = 0,1 #buy,sell day
        maxP= 0

        #whil r within the array
        while r< len(prices):
            if prices[r] > prices[l]:
                profit = prices[r] - prices[l]
                maxP= max(maxP,profit)
            else:
                l=r
            r+=1
        return maxP

        #two pointer l,r 0,1
        #to get profit prices[r]> prices[l]
        #keep track of profit using maxP
        #if prices[r] not > prices[l] then move l and r pointer
        