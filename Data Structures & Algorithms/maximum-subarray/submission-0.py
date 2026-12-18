class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        left, right, n = 0, 0, len(nums)
        total, count = nums[0], 0

        while left < n and right < n:
            count += nums[right]
            total = max(count, total)
            if count < 0: 
                left = right + 1
                right = left
                count = 0
            else: 
                right += 1
        return total