class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        o=0
        p=1
        mx=0
        while p<len(prices):
            if prices[p]>prices[o]:
                mx=max(mx,prices[p]-prices[o])
            else:
                o=p
            p+=1
        return mx
