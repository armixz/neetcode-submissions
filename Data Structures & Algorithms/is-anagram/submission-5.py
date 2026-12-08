class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        dicts = {}
        dictt = {}

        for c in s:
            if c not in dicts:
                dicts[c] = 0
            dicts[c] += 1


        for c in t:
            if c not in dictt:
                dictt[c] = 0
            dictt[c] += 1
        
        if dicts == dictt:
            return True
        else:
            return False