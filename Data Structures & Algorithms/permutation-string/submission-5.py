class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        from collections import Counter 

        n1, n2 = len(s1), len(s2)
        count1 = Counter()
        count2 = Counter()
        l, r = 0, n1 - 1

        for r in range(n1):
            if r == n2:
                return False
            count1[s1[r]] += 1
            count2[s2[r]] += 1     

        for r in range(n1-1,n2):
            if count1 == count2:
                return True
            elif r == n2-1:
                return False
            else: 
                count2[s2[l]] -= 1
                count2[s2[r+1]] += 1
                l += 1
        return False 