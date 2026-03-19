class Solution(object):
    def maxProfit(self, prices):
        """
        :type prices: List[int]
        :rtype: int
        """
        a = prices[0]
        p = 0
        for i in prices:
            if i < a:
                a = i
            if i - a > p:
                p = i - a
        return p
