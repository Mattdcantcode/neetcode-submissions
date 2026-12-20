class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        from collections import Counter 

        n1, n2 = len(s1), len(s2)
        count1 = Counter()
        count2 = Counter()
        l, r = 0, n1 - 1

# store all of characters in s1 in a dictionary and all of characters in s2 in a dictionary 
#loop through the window to check if at any point s2 dict = s1 dict 
#to check compare dictionaries  

        for r in range(n1):
            if r == n2:
                return False
            count1.update(s1[r])
            count2.update(s2[r])     

        for r in range(n1-1,n2):
            if count1 == count2:
                return True
            elif r == n2-1:
                return False
            else: 
                count2.subtract(s2[l])
                count2.update(s2[r+1])
                l += 1
        return False 