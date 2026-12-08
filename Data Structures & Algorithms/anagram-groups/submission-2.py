class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        gps = {}
        for s in strs:
            key = "".join(sorted(s))
            if key not in gps:
                gps[key] = []
            gps[key].append(s)
        return(list(gps.values()))
        
