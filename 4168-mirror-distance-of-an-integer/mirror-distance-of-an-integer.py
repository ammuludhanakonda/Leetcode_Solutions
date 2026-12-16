class Solution:
    def mirrorDistance(self, n: int) -> int:
        s = str(n)
        x = s[::-1]
        y = int(x)
        return abs(n-y)