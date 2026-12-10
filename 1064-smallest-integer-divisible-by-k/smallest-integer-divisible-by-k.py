class Solution:
    def smallestRepunitDivByK(self, k: int) -> int:
        rem = 1
        l = 1
        if k%2 == 0 or k%5 == 0:
            return -1
        else:
            while rem%k != 0:
                n = rem*10 + 1
                rem = n%k
                l += 1
            return l

