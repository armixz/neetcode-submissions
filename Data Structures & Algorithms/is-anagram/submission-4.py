class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        cs = {}
        ct = {}

        for c in s:
            if c not in cs:
                cs[c] = 0
            cs[c] += 1

        for c in t:
            if c not in ct:
                ct[c] = 0
            ct[c] += 1

        if cs == ct:
            return True
        else:
            return False