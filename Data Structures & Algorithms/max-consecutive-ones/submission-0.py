class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        l, r, n = 0, 0, len(nums)
        greatest = 0

        for r in range(n):
            if nums[r] == 1:
                greatest = max(greatest, r-l+1)
            else: l = r+1 
        return greatest