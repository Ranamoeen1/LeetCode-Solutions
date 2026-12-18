class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)
        
        # Build prefix sums
        pref_nums = [0] * (n + 1)
        pref_cost = [0] * (n + 1)
        for i in range(n):
            pref_nums[i + 1] = pref_nums[i] + nums[i]
            pref_cost[i + 1] = pref_cost[i] + cost[i]
            
        total_cost = pref_cost[n]
        
        # dp[l] = min cost to partition suffix nums[l..n-1]
        dp = [float('inf')] * (n + 1)
        dp[n] = 0
        
        # Fill dp from back to front
        for l in range(n - 1, -1, -1):
            suffix_cost = total_cost - pref_cost[l]
            for r in range(l, n):
                subarray_cost = (
                    pref_nums[r + 1] * (pref_cost[r + 1] - pref_cost[l])
                    + k * suffix_cost
                    + dp[r + 1]
                )
                if subarray_cost < dp[l]:
                    dp[l] = subarray_cost
                    
        return dp[0]