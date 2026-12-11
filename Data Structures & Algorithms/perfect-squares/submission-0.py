class Solution:
    def numSquares(self, n: int) -> int:
        dp = [float("inf")] * (n + 1)
        dp[0] = 0

        squares = [i * i for i in range(1, math.isqrt(n) + 1)]
        for target in range(1, n + 1):
            for sq in squares:
                if sq > target:
                    break
                dp[target] = min(dp[target], dp[target - sq] + 1)
        
        return int(dp[n])
        