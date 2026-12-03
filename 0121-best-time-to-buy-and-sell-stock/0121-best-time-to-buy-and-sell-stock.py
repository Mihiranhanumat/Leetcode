class Solution(object):
    def maxProfit(self, prices):
        maxPro= 0
        left = 0    
        right = 1

        while right<len(prices):
            if prices[left]<prices[right]:
                profit= prices[right]-prices[left]
                maxPro= max(profit,maxPro)

            else:
                left=right
            right+=1
        
        return maxPro

        