class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        n = len(nums)
        count = {0:1} 
        prefix = 0
        total = 0

        for i in range(1,n+1):
            
            prefix = prefix + nums[i-1]
            if prefix - k in count:
                total += count[prefix-k]
            count[prefix] = 1 + count.get(prefix,0)
            
           
            
        return total 

            

