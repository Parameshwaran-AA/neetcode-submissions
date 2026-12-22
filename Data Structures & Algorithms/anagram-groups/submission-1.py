class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        from collections import defaultdict

        # this is a dictonary that automatically creates a dictionary and 
        res = defaultdict(list)
        for s in strs:
            count = [0] * 26
            for c in s:
                count[ ord(c) - ord('a')] += 1
            res[tuple(count)].append(s)
        return list(res.values()) 

        