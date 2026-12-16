class Solution:
    def hammingDistance(self, x: int, y: int) -> int:
        cnt = 0
        m = max(x,y)
        while m:
            if (x ^ y) & 1:
                cnt += 1
            x = x >> 1
            y = y >> 1
            m = m >> 1
        return cnt