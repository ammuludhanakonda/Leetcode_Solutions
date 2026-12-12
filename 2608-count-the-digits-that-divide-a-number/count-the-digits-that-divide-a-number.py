class Solution:
    def countDigits(self, num: int) -> int:
        x = num
        cnt = 0
        while num > 0:
            r = num%10
            if x%r == 0 and r > 0:
                cnt += 1
            num = num//10
        return cnt