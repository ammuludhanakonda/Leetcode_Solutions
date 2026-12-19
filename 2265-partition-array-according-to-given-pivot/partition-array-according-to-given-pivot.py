class Solution:
    def pivotArray(self, nums: list[int], pivot: int) -> list[int]:
        res = []
        for i in range(len(nums)):
            if nums[i] < pivot:
                res.append(nums[i])
        for i in range(len(nums)):
            if nums[i] == pivot:
                res.append(nums[i])
        for i in range(len(nums)):
            if nums[i] > pivot:
                res.append(nums[i])
        return res