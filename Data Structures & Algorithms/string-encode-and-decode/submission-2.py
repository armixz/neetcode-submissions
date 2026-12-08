class Solution:

    def encode(self, strs: List[str]) -> str:
        l = []
        for s in strs:
            l.append(str(len(s)))
            l.append("#")
            l.append(s)
        return "".join(l)

    def decode(self, s: str) -> List[str]:
        l = []
        i = 0

        while i < len(s):
            j = i
            while s[j] != "#":
                j += 1
            dist = int(s[i:j])
            i = j + 1
            j = i + dist
            l.append(s[i:j])
            i = j

        return l

