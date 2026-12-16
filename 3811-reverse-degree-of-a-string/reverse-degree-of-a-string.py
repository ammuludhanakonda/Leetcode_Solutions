class Solution:
    def reverseDegree(self, s: str) -> int:
        score = 0
        for i in range(len(s)):
            x = (ord('a') - ord(s[i])+26) * (i+1)
            score += x
        return score