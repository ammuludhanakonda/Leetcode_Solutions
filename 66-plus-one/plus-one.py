class Solution:
    def plusOne(self, digits: list[int]) -> list[int]:
        r = "".join(map(str , digits))
        x = int(r)
        y = x+1
        z = list(map(int , str(y)))
        return z