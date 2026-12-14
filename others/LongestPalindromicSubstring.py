# Problem: https://leetcode.com/problems/longest-palindromic-substring/
# Leetcode MEDIUM


class Solution:
    @staticmethod
    def longestPalindrome(s: str) -> str:
        best_start = best_end = 0
        for center in range(len(s)):
            for right in (center, center + 1):
                left = center
                while left >= 0 and right < len(s) and s[left] == s[right]:
                    left -= 1
                    right += 1
                if right - left - 1 > best_end - best_start:
                    best_start, best_end = left + 1, right
        return s[best_start:best_end]
