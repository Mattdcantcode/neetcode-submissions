class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        n1 = len(s)
        n2 = len(t)
        p = 0
        for i in range(n2):
            if p == n1: 
                return True
            if t[i] == s[p]:
                p += 1
            if p == n1: 
                return True
        return False