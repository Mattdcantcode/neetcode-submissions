class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        left, right, n = 0, 0, len(s)
        longest = 0
        current = {}

        while right < n:
            if s[right] in current:
                left = max(current[s[right]] + 1,left)
                current[s[right]] = right
            else:
                current[s[right]] = right
            right += 1
            longest = max(longest, right - left)
        return longest