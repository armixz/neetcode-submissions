class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        
        ss = sorted(s)
        st = sorted(t)
        # print(ss)

        if len(ss) != len(st):
            return False
        
        for i in range(len(ss)):
            if ss[i] != st[i]:
                return False
        return True