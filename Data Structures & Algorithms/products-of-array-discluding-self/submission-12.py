class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)

        left_pass = [1] * n 
        right_pass = [1] *  n
        for i in range(1,n):
            left_pass[i] = nums[i-1]*left_pass[i-1]
        for i in range(n-1,0,-1):
            right_pass[i-1] = nums[i]*right_pass[i]
        
        res = [1] * n
        for i in range(n):
            res[i] = left_pass[i]*right_pass[i]
        return res