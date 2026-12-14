import contextlib
import io
import itertools
import math
from pathlib import Path
import runpy
import statistics
import unittest


def solution(name):
    root = Path(__file__).parent
    path = root / "others" / (name + ".py")
    if not path.exists():
        path = next((root / "blind75" / name).glob("*.py"))
    with contextlib.redirect_stdout(io.StringIO()):
        return runpy.run_path(str(path))["Solution"]()


class Solutions(unittest.TestCase):
    def test_median(self):
        solver = solution("MedianOfTwoSortedArrays")
        arrays = [list(a) for n in range(5) for a in itertools.combinations_with_replacement([-1, 0, 2], n)]
        for a, b in itertools.product(arrays, repeat=2):
            if a or b:
                expected = statistics.median(a + b)
                self.assertEqual(solver.findMedianSortedArrays(a, b), expected)
                self.assertEqual(solver.findMedianSortedArrays2(a, b), expected)

    def test_palindrome(self):
        solver = solution("LongestPalindromicSubstring")
        for text in ["", "a", "abba", "babad", "abcba", "cbbd", "aaaa"]:
            best = solver.longestPalindrome(text)
            self.assertIn(best, text)
            self.assertEqual(best, best[::-1])
            for i in range(len(text)):
                for j in range(i + 1, len(text) + 1):
                    if text[i:j] == text[i:j][::-1]:
                        self.assertLessEqual(j - i, len(best))

    def test_pairs(self):
        for name in ["TwoSum", "Two Sum"]:
            solver = solution(name)
            self.assertEqual(solver.twoSum([3, 2, 4], 6), [1, 2])
            self.assertEqual(solver.twoSum([3, 3], 6), [0, 1])

    def test_products(self):
        solver = solution("Product of Array Except Self")
        for values in itertools.product([-1, 0, 2], repeat=4):
            self.assertEqual(solver.productExceptSelf(list(values)),
                             [math.prod(values[:i] + values[i+1:]) for i in range(4)])

    def test_codec(self):
        codec = solution("Encode and Decode Strings")
        for items in [[], [""], ["#", "12#34", "ü", "a" * 20]]:
            self.assertEqual(codec.decode(codec.encode(items)), items)
        for bad in ["1", "9#abc", "-1#"]:
            with self.assertRaises(ValueError):
                codec.decode(bad)

    def test_collections(self):
        self.assertTrue(solution("Contains Duplicate").hasDuplicate([1, 1]))
        self.assertTrue(solution("Valid Anagram").isAnagram("cat", "act"))
        self.assertEqual(solution("Group Anagrams").groupAnagrams(["cat", "act"]), [["cat", "act"]])
        self.assertEqual(solution("Top K Frequent Elements").topKFrequent([2, 1, 2], 1), [2])
