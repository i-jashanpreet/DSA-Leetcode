class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        n = len(word1)
        m = len(word2)
        memo = [[-1]*m for _ in range(n)]
        def f(i, j):
            if i == n:
                return m - j
            if j == m:
                return n - i
            if memo[i][j]!=-1:
                return memo[i][j]
            if word1[i] == word2[j]:
                memo[i][j]= f(i+1, j+1)
            else:
                ins = 1 + f(i, j+1)
                dele = 1 + f(i+1, j)
                rep = 1 + f(i+1, j+1)
                memo[i][j]= min(ins, dele, rep)
            return memo[i][j]
        return f(0, 0)
        