from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        res=defaultdict(list)

        for i in strs:
            res["".join(sorted(i))].append(i)

        return list(res.values())
        