import unittest


# 将你的源代码类放在这里（或者通过 import 引入）
class Solution(object):
    def __init__(self):
        self.cache = {}

    def isScramble(self, s1, s2):
        if s1 == s2:
            return True
        if s1 + s2 in self.cache:
            return self.cache[s1 + s2]
        if len(s1) != len(s2) or sorted(s1) != sorted(s2):
            self.cache[s1 + s2] = False
            return False
        for index in range(1, len(s1)):
            if self.isScramble(s1[:index], s2[:index]) and self.isScramble(
                s1[index:], s2[index:]
            ):
                self.cache[s1 + s2] = True
                return True
            if self.isScramble(s1[:index], s2[-index:]) and self.isScramble(
                s1[index:], s2[0:-index]
            ):
                self.cache[s1 + s2] = True
                return True

        self.cache[s1 + s2] = False
        return False


class TestIsScramble(unittest.TestCase):
    def setUp(self):
        # 注意：因为 Solution 内部有缓存，每个测试用例使用独立的实例
        self.solution = Solution()

    def test_example_1(self):
        """测试示例 1: 'great' 和 'rgeat'"""
        s1, s2 = "great", "rgeat"
        self.assertTrue(self.solution.isScramble(s1, s2))

    def test_example_2(self):
        """测试示例 2: 'abcde' 和 'caebd'"""
        s1, s2 = "abcde", "caebd"
        self.assertFalse(self.solution.isScramble(s1, s2))

    def test_example_3(self):
        """测试示例 3: 单字符 'a' 和 'a'"""
        s1, s2 = "a", "a"
        self.assertTrue(self.solution.isScramble(s1, s2))

    def test_simple_swap(self):
        """测试: 简单的单步交换"""
        s1, s2 = "ab", "ba"
        self.assertTrue(self.solution.isScramble(s1, s2))

    def test_no_swap(self):
        """测试: 完全相同的字符串"""
        s1, s2 = "abcd", "abcd"
        self.assertTrue(self.solution.isScramble(s1, s2))

    def test_different_chars(self):
        """测试: 字符集不同，直接剪枝"""
        s1, s2 = "abc", "def"
        self.assertFalse(self.solution.isScramble(s1, s2))

    def test_complex_scramble(self):
        """测试: 较复杂的递归交换"""
        # "abcd" -> "a/bcd" -> "a/b/cd" -> "a/d/cb" (交换cd) -> "d/cb/a" (交换整体) -> "dcba"
        s1, s2 = "abcd", "dcba"
        self.assertTrue(self.solution.isScramble(s1, s2))

    def test_partial_match_fail(self):
        """测试: 字符相同但无法通过合法分割得到"""
        s1, s2 = "abcd", "bdac"
        self.assertFalse(self.solution.isScramble(s1, s2))


if __name__ == "__main__":
    unittest.main()
