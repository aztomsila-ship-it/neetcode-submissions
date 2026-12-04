class Solution:
    def isPalindrome(self, ans: str) -> bool:
        right = []
        left = []
        n = len(ans)

        for i in range(n):
            if ans[i].isalnum():
                right.append(ans[i].lower())

        for j in range(n - 1, -1, -1):
            if ans[j].isalnum():
                left.append(ans[j].lower())

        for k in range(len(right)):
            if right[k] != left[k]:
                return False

        return True