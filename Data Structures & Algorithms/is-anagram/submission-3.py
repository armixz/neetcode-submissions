class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        counts = {}
        countt = {}

        for c in s:
            if c not in counts:
                counts[c] = 0
            counts[c] += 1
        

        for c in t:
            if c not in countt:
                countt[c] = 0
            countt[c] += 1
        
        return counts == countt