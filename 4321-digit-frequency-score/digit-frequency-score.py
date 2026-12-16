class Solution:
    def digitFrequencyScore(self, n: int) -> int:
        l = []
        while(n > 0):
            r = n%10
            l.append(r)
            n = n//10
        
        freq = {}
        for i in l:
            freq[i] = freq.get(i , 0)+1
        
        score = 0
        for key , value in freq.items():
            score += key*value
        return score