class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        res = 0
        current = set()

        for i in range(len(s)):
            while s[i] in current:
                current.discard(s[i - len(current)])
            current.add(s[i])
            res = max(res, len(current))
        return res