class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}
        buckets = [[] for i in range(len(nums)+1)]

        for n in nums:
            count[n] = 1 + count.get(n,0)
        for num, ch in count.items():
            buckets[ch].append(num)
        
        res = []
        for ch in range(len(buckets)-1,0,-1):
            for num in buckets[ch]:
                res.append(num)
                if len(res) == k:
                    return res