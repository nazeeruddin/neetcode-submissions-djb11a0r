class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = defaultdict(list)

        for str in strs:
            azarray = [0]*26
            for c in str:
                azarray[ord(c)-(ord("a"))] +=1
            res[tuple(azarray)].append(str)
        return list(res.values())

        