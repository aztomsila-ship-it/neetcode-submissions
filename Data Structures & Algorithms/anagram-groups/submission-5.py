class Solution(object):
    def groupAnagrams(self,strs):
        anagram_map = defaultdict(list)
        for s in strs:
            key = tuple(sorted(s))
            anagram_map[key].append(s)
        return list(anagram_map.values())
                    