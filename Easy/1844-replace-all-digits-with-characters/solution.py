# Problem: #1844 - Replace All Digits with Characters
# Difficulty: Easy
# Language: Python3
# URL: https://leetcode.com/problems/replace-all-digits-with-characters/
# Submitted: 2026-12-14
# Tags: String
class Solution:
    def replaceDigits(self, s: str) -> str:
        answer = ''

        for i in range(len(s)):
            if i % 2 == 0:
                answer += s[i]
            else:
                answer += chr(ord(answer[-1]) + int(s[i]))

        return answer
