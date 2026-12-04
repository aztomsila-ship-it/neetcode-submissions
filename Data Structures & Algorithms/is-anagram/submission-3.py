class Solution:
    def isAnagram(self,ans,art):
        if len(ans)==len(art) and sorted(ans)==sorted(art):
            return True
        return False

        