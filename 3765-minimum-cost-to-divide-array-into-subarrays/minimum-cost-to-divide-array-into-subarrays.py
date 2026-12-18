class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)
        N = [0, *accumulate(nums)]  # N[i] = sum(nums[:i])
        S = [*accumulate(cost[::-1])][::-1]  # S[i] = sum(cost[i:])

        dp = [0] * (n + 1)
        for j in range(1, n + 1):
            dp[j] = min(dp[i] + (N[j] - N[i] + k) * S[i] for i in range(j))

        return dp[n]