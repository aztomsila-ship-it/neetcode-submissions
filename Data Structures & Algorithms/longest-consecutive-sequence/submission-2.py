class Solution:
    def longestConsecutive(self, ans):
        if len(ans) == 0:
            return 0
        visited = set(ans)
        longest = 0
        for num in visited:
            if num - 1 not in visited:
                current_num = num
                current_streak = 1
                while current_num + 1 in visited:
                    current_num += 1
                    current_streak += 1
                longest = max(longest, current_streak)
        return longest