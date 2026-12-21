class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        dp = [0 for i in range(amount+1)]
        for i in range(1, amount+1):
            min_ways = 10**9+7
            for coin in coins:
                if i-coin>=0:
                    min_ways = min(min_ways, dp[i-coin])
            
            dp[i]=min_ways+1
        
        return dp[-1] if dp[-1] < 10**9+7 else -1