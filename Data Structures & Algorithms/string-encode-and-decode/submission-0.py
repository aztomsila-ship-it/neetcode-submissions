class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ""
        for s in strs:
            res += str(len(s)) + "#" + s
        return res

    def decode(self, s: str) -> List[str]:
        res = []
        i = 0
        
        while i < len(s):
            # Find the index of the next '#' starting from position i
            hash_idx = s.find("#", i)
            
            # Grab the length number right before '#'
            length = int(s[i:hash_idx])
            
            # Grab the word right after '#'
            start = hash_idx + 1
            end = start + length
            res.append(s[start:end])
            
            # Jump i to the end of this word for the next round
            i = end
            
        return res
