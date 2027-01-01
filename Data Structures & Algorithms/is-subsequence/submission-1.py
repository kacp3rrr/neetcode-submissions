class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        if not len(s):
            return True
        pos = 0
        for c in t:
            if c == s[pos]:
                pos += 1
            if pos == len(s):
                return True
        return False