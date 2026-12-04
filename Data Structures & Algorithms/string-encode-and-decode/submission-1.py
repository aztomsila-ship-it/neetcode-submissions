class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ""
        for s in strs:
            res +=  str(len(s)) + "#" + s
        return res

    def decode(self, s: str) -> List[str]:
        res = []
        i = 0
        while i < len(s):
            hash_idx = s.find("#", i)
            length = int(s[i:hash_idx])
            start = hash_idx + 1
            end = start + length
            res.append(s[start:end])
            i = end
            
        return res
