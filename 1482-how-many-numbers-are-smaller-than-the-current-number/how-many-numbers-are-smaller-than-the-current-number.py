class Solution:
    def smallerNumbersThanCurrent(self, nums: list[int]) -> list[int]:
        l = []
        for i in range(len(nums)):
            cnt = 0
            for j in range(len(nums)):
                if i != j and nums[i] > nums[j]:
                    cnt += 1
            l.append(cnt)
        return l