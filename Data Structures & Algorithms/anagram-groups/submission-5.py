class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        dic = defaultdict(list)
        for s in strs:
            sortedS = ''.join(sorted(s))
            dic[sortedS].append(s)
            # print(dic)
        return list(dic.values())