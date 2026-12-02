class Solution:
    def shuffle(self, nums: List[int], n: int) -> List[int]:
        res = []
        mid = len(nums)//2
        x = nums[:mid]
        y = nums[mid:]
        for i in range(len(nums)):
            if i%2 == 0:
                res.append(x[i//2])
            else:
                res.append(y[i//2])
        return res