class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l, r, n = 0, 0, len(s)
        best = 0
        d = {}
        highest = 0

        for r in range(n):
            d[s[r]] = 1 + d.get(s[r],0)
            highest = max(highest,d[s[r]])
            if r + 1 - l - highest - k > 0:
                d[s[l]] -= 1
                l += 1
            best = max (r + 1 - l, best)
        return best
        