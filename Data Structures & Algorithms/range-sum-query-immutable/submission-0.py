class NumArray:

    def __init__(self, nums: List[int]):
        n = len(nums)
        self.left_pass = [0] * n
        self.right_pass = [0] * n

        for i in range(1,n):
            self.left_pass[i] = self.left_pass[i-1] + nums[i-1]
        for i in range(n-1, 0, -1): 
            self.right_pass[i-1] = self.right_pass[i] + nums[i]
        self.total = self.left_pass[n-1] + nums[n-1]


    def sumRange(self, left: int, right: int) -> int:
        return self.total - self.right_pass[right]-self.left_pass[left]        


# Your NumArray object will be instantiated and called as such:
# obj = NumArray(nums)
# param_1 = obj.sumRange(left,right)