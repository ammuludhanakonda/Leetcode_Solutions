class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        nums.sort()
        n = len(nums)
        p1 = (nums[n-1]-1)*(nums[n-2]-1)
        return p1