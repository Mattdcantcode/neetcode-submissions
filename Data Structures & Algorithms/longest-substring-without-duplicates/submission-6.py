class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        left, right, n = 0, 0, len(s)
        longest = 0
        current = set()

        while right < n:
            if s[right] in current:
                current.remove(s[left])
                left += 1
            else:
                current.add(s[right])
                right += 1
            longest = max(longest, right - left)
        return longest