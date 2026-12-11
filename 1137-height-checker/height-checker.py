class Solution:
    def heightChecker(self, heights: list[int]) -> int:
        x = []
        for i in heights:
            x.append(i)
        heights.sort()
        cnt = 0
        for i in range(len(heights)):
            if heights[i] != x[i]:
                cnt += 1
        return cnt