class NumArray:

    def __init__(self, nums: List[int]):
        self.nums = nums
        self.computed = {} # map of (left, right) to sum

    def sumRange(self, left: int, right: int) -> int:
        if left > right:
            return 0
        if (left, right) in self.computed:
            return self.computed[(left, right)]
        else:
            res = sum(self.nums[left:right+1])
            self.computed[(left, right)] = res
            return res


# Your NumArray object will be instantiated and called as such:
# obj = NumArray(nums)
# param_1 = obj.sumRange(left,right)