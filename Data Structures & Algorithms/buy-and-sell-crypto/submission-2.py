class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        left, right, n = 0, 0, len(prices)
        profit = 0
        while right < n:
            print(left,right)
            print(prices[right]-prices[left])
            profit = max(prices[right]-prices[left], profit)
            if prices[right] >= prices[left]:
                right += 1
            else:
                left = right
        return profit