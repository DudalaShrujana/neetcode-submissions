class Solution:
    def minExtraChar(self, s: str, dictionary: List[str]) -> int:
        words = set(dictionary)
        memo = {}

        def dp(i: int) -> int:
            if i == len(s):
                return 0
            
            if i in memo:
                return memo[i]
            
            res = 1 + dp(i + 1)

            for word in words:
                if s.startswith(word, i):
                    res = min(res, dp(i + len(word)))
            

            memo[i] = res
            return res
        return dp(0)
        