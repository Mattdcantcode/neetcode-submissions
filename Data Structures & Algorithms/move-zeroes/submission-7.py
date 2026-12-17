class Solution:
    def moveZeroes(self, nums: List[int]) -> None:
        left = 0
        right = 0
        n = len(nums)

        for i in range(n):
            if nums[right] != 0:
                if right != left:    
                    nums[left] = nums[right]
                    nums[right]= 0
                right += 1
                left += 1
            else: 
                right += 1
        