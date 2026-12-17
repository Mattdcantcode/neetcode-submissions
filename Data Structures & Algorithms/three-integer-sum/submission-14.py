class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        n = len(nums)
        nums.sort()
        res = [] 
        print(nums)
        for i in range(n-2):
            left = i+1 
            right = n-1
            if i > 0 and nums[i] == nums[i-1]:
                continue
            while left < right:
                if nums[i] + nums[left] + nums[right] > 0:
                    right -= 1
                elif nums[i] + nums[left] + nums[right] < 0:
                    left += 1
                else:   
                    res.append([nums[i],nums[left], nums[right]])
                    r = right
                    while right >=0 and nums[r] == nums[right]:
                        right -= 1

        return res