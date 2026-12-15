class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        d = {}
        for i in range(len(strs)):
            item = "".join(sorted(strs[i]))
            if item in d:
                d[item].append(strs[i])
            else:
                d[item] = [strs[i]] 
        return list(d.values())