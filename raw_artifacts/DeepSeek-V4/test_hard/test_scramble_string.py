import unittest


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


class TestScrambleString(unittest.TestCase):
    def test_example1(self):
        """测试示例1: s1='great', s2='rgeat'"""
        solution = Solution()
        s1, s2 = "great", "rgeat"
        expected = True
        self.assertEqual(solution.isScramble(s1, s2), expected)

    def test_example2(self):
        """测试示例2: s1='abcde', s2='caebd'"""
        solution = Solution()
        s1, s2 = "abcde", "caebd"
        expected = False
        self.assertEqual(solution.isScramble(s1, s2), expected)

    def test_example3(self):
        """测试示例3: s1='a', s2='a'"""
        solution = Solution()
        s1, s2 = "a", "a"
        expected = True
        self.assertEqual(solution.isScramble(s1, s2), expected)

    def test_single_character_different(self):
        """测试单字符不同"""
        solution = Solution()
        s1, s2 = "a", "b"
        expected = False
        self.assertEqual(solution.isScramble(s1, s2), expected)

    def test_two_characters_same(self):
        """测试两个字符相同"""
        solution = Solution()
        s1, s2 = "ab", "ab"
        expected = True
        self.assertEqual(solution.isScramble(s1, s2), expected)

    def test_two_characters_swapped(self):
        """测试两个字符交换"""
        solution = Solution()
        s1, s2 = "ab", "ba"
        expected = True
        self.assertEqual(solution.isScramble(s1, s2), expected)

    def test_two_characters_different(self):
        """测试两个字符不同"""
        solution = Solution()
        s1, s2 = "ab", "cd"
        expected = False
        self.assertEqual(solution.isScramble(s1, s2), expected)

    def test_three_characters(self):
        """测试三个字符"""
        solution = Solution()
        test_cases = [
            ("abc", "abc", True),
            ("abc", "acb", True),
            ("abc", "bac", True),
            ("abc", "bca", True),
            ("abc", "cab", True),
            ("abc", "cba", True),
            ("abc", "abd", False),
        ]
        for s1, s2, expected in test_cases:
            with self.subTest(s1=s1, s2=s2):
                solution = Solution()  # Reset cache
                self.assertEqual(solution.isScramble(s1, s2), expected)

    def test_four_characters(self):
        """测试四个字符"""
        solution = Solution()
        test_cases = [
            ("abcd", "abcd", True),
            ("abcd", "abdc", True),
            ("abcd", "acbd", True),
            ("abcd", "acdb", True),
            ("abcd", "adbc", True),
            ("abcd", "adcb", True),
            ("abcd", "bacd", True),
            ("abcd", "badc", True),
            ("abcd", "bcad", True),
            ("abcd", "bcda", True),
            ("abcd", "bdac", True),
            ("abcd", "bdca", True),
            ("abcd", "cabd", True),
            ("abcd", "cadb", True),
            ("abcd", "cbad", True),
            ("abcd", "cbda", True),
            ("abcd", "cdab", True),
            ("abcd", "cdba", True),
            ("abcd", "dabc", True),
            ("abcd", "dacb", True),
            ("abcd", "dbac", True),
            ("abcd", "dbca", True),
            ("abcd", "dcab", True),
            ("abcd", "dcba", True),
        ]
        for s1, s2, expected in test_cases:
            with self.subTest(s1=s1, s2=s2):
                solution = Solution()  # Reset cache
                self.assertEqual(solution.isScramble(s1, s2), expected)

    def test_all_same_characters(self):
        """测试所有字符相同"""
        solution = Solution()
        s1, s2 = "aaaaa", "aaaaa"
        expected = True
        self.assertEqual(solution.isScramble(s1, s2), expected)

    def test_different_lengths(self):
        """测试不同长度（虽然约束说长度相同）"""
        solution = Solution()
        s1, s2 = "abc", "abcd"
        expected = False
        self.assertEqual(solution.isScramble(s1, s2), expected)

    def test_same_letters_different_order(self):
        """测试相同字母不同顺序"""
        solution = Solution()
        s1, s2 = "abcde", "edcba"
        expected = True
        self.assertEqual(solution.isScramble(s1, s2), expected)

    def test_complex_scramble(self):
        """测试复杂乱序"""
        solution = Solution()
        s1, s2 = "great", "taerg"
        expected = True
        self.assertEqual(solution.isScramble(s1, s2), expected)

    def test_not_scramble_with_same_letters(self):
        """测试相同字母但不是乱序"""
        solution = Solution()
        s1, s2 = "abcde", "caebd"
        expected = False
        self.assertEqual(solution.isScramble(s1, s2), expected)

    def test_long_string(self):
        """测试长字符串"""
        solution = Solution()
        s1 = "abcdefghijklmnopqrstuvwxyz"
        s2 = "zyxwvutsrqponmlkjihgfedcba"
        expected = True
        self.assertEqual(solution.isScramble(s1, s2), expected)

    def test_medium_string(self):
        """测试中等长度字符串"""
        solution = Solution()
        s1 = "abcd" * 5
        s2 = "dcba" * 5
        expected = True
        self.assertEqual(solution.isScramble(s1, s2), expected)

    def test_string_with_repeated_chars(self):
        """测试有重复字符的字符串"""
        solution = Solution()
        test_cases = [
            ("aabb", "abab", True),
            ("aabb", "baab", True),
            ("aabb", "bbaa", True),
            ("aabb", "baba", True),
            ("aabb", "aabb", True),
            ("aabb", "abba", True),
            ("aaab", "abaa", True),
            ("aaab", "aaab", True),
        ]
        for s1, s2, expected in test_cases:
            with self.subTest(s1=s1, s2=s2):
                solution = Solution()  # Reset cache
                self.assertEqual(solution.isScramble(s1, s2), expected)

    def test_upper_lower_case(self):
        """测试大小写（虽然约束说小写）"""
        solution = Solution()
        s1, s2 = "Abc", "cAb"
        # 由于只比较小写，这里测试实际行为
        expected = sorted("Abc") == sorted("cAb") and len(s1) == len(s2)
        self.assertEqual(solution.isScramble(s1, s2), expected)

    def test_cache_functionality(self):
        """测试缓存功能"""
        solution = Solution()
        s1, s2 = "abc", "cba"
        # 第一次调用
        result1 = solution.isScramble(s1, s2)
        # 第二次调用应该使用缓存
        result2 = solution.isScramble(s1, s2)
        self.assertEqual(result1, result2)
        # 检查缓存是否包含该组合
        self.assertIn(s1 + s2, solution.cache)

    def test_performance_30_chars(self):
        """测试30个字符的性能（约束最大长度）"""
        solution = Solution()
        s1 = "a" * 15 + "b" * 15
        s2 = "b" * 15 + "a" * 15
        expected = True
        self.assertEqual(solution.isScramble(s1, s2), expected)

    def test_non_scramble_with_different_counts(self):
        """测试字符计数不同，不是乱序"""
        solution = Solution()
        s1, s2 = "aabbc", "aabcc"
        expected = False
        self.assertEqual(solution.isScramble(s1, s2), expected)

    def test_reverse_string(self):
        """测试反转字符串"""
        solution = Solution()
        s1 = "abcdefghijklmnop"
        s2 = "ponmlkjihgfedcba"
        expected = True
        self.assertEqual(solution.isScramble(s1, s2), expected)

    def test_identical_string(self):
        """测试相同字符串"""
        solution = Solution()
        s1 = s2 = "hello"
        expected = True
        self.assertEqual(solution.isScramble(s1, s2), expected)

    def test_all_distinct_characters(self):
        """测试所有字符都不同"""
        solution = Solution()
        s1 = "abcdefghi"
        s2 = "ihgfedcba"
        expected = True
        self.assertEqual(solution.isScramble(s1, s2), expected)

    def test_complex_scenario(self):
        """测试复杂场景"""
        solution = Solution()
        s1 = "abcdefghijklmn"
        s2 = "gfedcba" + "nmlkjih"
        # 如果拆分方式匹配，这可能是乱序
        # 根据算法，如果拆分对称，应该是True
        expected = True
        self.assertEqual(solution.isScramble(s1, s2), expected)

    def test_no_scramble_with_same_count(self):
        """测试相同字符计数但不是乱序"""
        solution = Solution()
        s1, s2 = "abcd", "badc"
        expected = True  # "badc" 可以通过分割得到
        self.assertEqual(solution.isScramble(s1, s2), expected)

    def test_edge_case_two_different(self):
        """测试两个不同字符的边界情况"""
        solution = Solution()
        test_cases = [
            ("ab", "cd", False),
            ("ab", "ab", True),
            ("ab", "ba", True),
            ("aa", "aa", True),
            ("aa", "ab", False),
        ]
        for s1, s2, expected in test_cases:
            with self.subTest(s1=s1, s2=s2):
                solution = Solution()  # Reset cache
                self.assertEqual(solution.isScramble(s1, s2), expected)


if __name__ == "__main__":
    unittest.main()
