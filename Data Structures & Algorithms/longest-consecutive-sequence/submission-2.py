class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        s = set(nums)
        maximum_length = 0

        for x in s:
            length = 1
            num = x+1
            if x-1 in s:
                continue
            while num in s:
                
                num +=1
                length += 1
            if length > maximum_length:
                maximum_length = length 
        return maximum_length