class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        n = len(nums) 
        s = set()
        for i in range(n):
            missing = target - nums[i]
            if missing in s:
                j = nums.index(missing)
                print(j)
                return [j,i]
            else: 
                s.add(nums[i])