class Solution(object):
    def hasDuplicate(self,ans):
        seen = set()
        for num in ans:
            if num in seen:
                return True
            seen.add(num)
        return False
