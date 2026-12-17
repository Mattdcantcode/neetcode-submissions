class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        n = len(nums)
        nums.sort()
        res = [] 
        print(nums)
        for i in range(n-2):
            left = i+1 
            right = n-1
            while left < right:
                if nums[i] + nums[left] + nums[right] > 0:
                    right -= 1
                elif nums[i] + nums[left] + nums[right] < 0:
                    left += 1
                else:
                    if [nums[i],nums[left], nums[right]] in res:
                        right -= 1
                        continue
                        
                    res.append([nums[i],nums[left], nums[right]])
                    right -= 1
        return res