class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        left, right = 0, 1
        max_len = 0
        while right < len(prices):
            if prices[left] < prices[right]:
                max_len = max(max_len, prices[right] - prices[left])
            else:
                left = right
            right += 1
        return max_len