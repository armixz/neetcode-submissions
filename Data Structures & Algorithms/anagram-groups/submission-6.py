class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        count = {}
        for s in strs:
            sortedS = ''.join(sorted(s))
            if sortedS not in count:
                count[sortedS] = []
            count[sortedS].append(s)
        return list(count.values())