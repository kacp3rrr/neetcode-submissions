class NumArray:

    def __init__(self, nums: List[int]):
        self.nums = nums
        self.prefix = [0 for _ in range(len(nums) + 1)]
        self.prefix[1] = nums[0]
        for i in range(len(nums)):
            self.prefix[i+1] = nums[i] + self.prefix[i] 


    def sumRange(self, left: int, right: int) -> int:
        if left > right:
            return 0
        return self.prefix[right+1] - self.prefix[left]


# Your NumArray object will be instantiated and called as such:
# obj = NumArray(nums)
# param_1 = obj.sumRange(left,right)