class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        p = 0
        for ch in t:
            if p < len(s) and ch == s[p]:
                p += 1
        return p == len(s)