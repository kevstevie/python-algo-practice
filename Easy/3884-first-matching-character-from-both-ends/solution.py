# Problem: #3884 - First Matching Character From Both Ends
# Difficulty: Easy
# Language: Python3
# URL: https://leetcode.com/problems/first-matching-character-from-both-ends/
# Submitted: 2026-12-05
# Tags: Two Pointers, String
class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        for i in range(len(s)):
            if s[i] == s[(-i-1)]:
                return i
        return -1
