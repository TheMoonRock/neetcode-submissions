class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        max_len = 0
        left, right = 0, 1
        while right < len(prices):
            if prices[right] > prices[left]:
                max_len = max(max_len, prices[right] - prices[left])
            else:
                left = right
            right += 1
        return max_len