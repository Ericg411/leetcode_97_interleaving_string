import unittest
from solution import Solution

class TestSolution(unittest.TestCase):
    def setUp(self):
        self.solution = Solution()

    def test_interleave(self):
        # Test cases where s3 is an interleaving of s1 and s2
        self.assertTrue(self.solution.isInterleave("aabcc", "dbbca", "aadbbcbcac"))
        self.assertTrue(self.solution.isInterleave("", "", ""))
        self.assertTrue(self.solution.isInterleave("a", "", "a"))
        self.assertTrue(self.solution.isInterleave("", "b", "b"))
        self.assertTrue(self.solution.isInterleave("abc", "def", "abdecf"))

    def test_not_interleave(self):
        # Test cases where s3 is not an interleaving of s1 and s2
        self.assertFalse(self.solution.isInterleave("aabcc", "dbbca", "aadbbbacccc"))
        self.assertFalse(self.solution.isInterleave("a", "b", "abx"))
        self.assertFalse(self.solution.isInterleave("abc", "def", "abcdefg"))

    def test_edge_cases(self):
        # Edge cases
        self.assertFalse(self.solution.isInterleave("abc", "def", ""))
        self.assertFalse(self.solution.isInterleave("", "", "a"))
        self.assertTrue(self.solution.isInterleave("", "abc", "abc"))
        self.assertTrue(self.solution.isInterleave("abc", "", "abc"))
        self.assertFalse(self.solution.isInterleave("abc", "abc", "ab"))

if __name__ == "__main__":
    unittest.main()
