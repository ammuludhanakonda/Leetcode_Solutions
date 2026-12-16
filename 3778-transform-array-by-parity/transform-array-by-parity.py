class Solution:
    def transformArray(self, nums: List[int]) -> List[int]:
        l = []
        for x in nums:
            if x%2 == 0:
                l.append(0)
            else:
                l.append(1)
        l.sort()
        return l