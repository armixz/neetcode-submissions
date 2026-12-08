class Solution:

    def encode(self, strs: List[str]) -> str:
        l = []
        for s in strs:
            l.append(str(len(s)))
            l.append("#")
            l.append(s)
        return "".join(l)
        
    # 5#hello2#ab
    def decode(self, s: str) -> List[str]:
        l = []
        left = 0

        while left < len(s):
            right = left
            while s[right] != "#":
                right += 1
            distance = int(s[left:right])
            start = right + 1
            l.append(s[start:start+distance])
            left = start + distance
        return l


