class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        nums.sort()
        n = len(nums)
        p1 = (nums[n-1]-1)*(nums[n-2]-1)
        p2 = nums[0]*nums[1]
        #return max(p1,p2)
        return p1