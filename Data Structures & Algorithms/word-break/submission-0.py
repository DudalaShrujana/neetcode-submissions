class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        words = set(wordDict)
        n = len(s)
        dp =[False] * (n + 1)
        dp[n] = True

        for i in range(n - 1, -1, -1):
            for w in words:
                end = i + len(w)
                if end <= n and s[i:end] == w and dp[end]:
                    dp[i] = True
                    break
        
        return dp[0]