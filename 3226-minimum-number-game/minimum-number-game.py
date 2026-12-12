class Solution:
    def numberGame(self, nums: List[int]) -> List[int]:
        res = []
        nums.sort()
        for i in range(0 , len(nums) , 2):
            s = nums[i]
            nums[i] = nums[i+1]
            nums[i+1] = s
        return nums