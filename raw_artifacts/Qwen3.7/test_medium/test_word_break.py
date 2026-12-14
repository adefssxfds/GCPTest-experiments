import unittest
from typing import List, Set


def word_break(s: str, word_dict: List[str]) -> bool:
    """
    动态规划解法（正向遍历）
    """
    if not s or not word_dict:
        return False
    
    word_set: Set[str] = set(word_dict)
    n = len(s)
    
    # dp[i] represents whether s[0:i] can be segmented
    dp = [False] * (n + 1)
    dp[0] = True  # Empty string can always be segmented
    
    for i in range(1, n + 1):
        for j in range(i):
            # If s[0:j] can be segmented and s[j:i] is in dictionary
            if dp[j] and s[j:i] in word_set:
                dp[i] = True
                break
    
    return dp[n]


def word_break_optimized(s: str, word_dict: List[str]) -> bool:
    """
    动态规划解法（反向遍历，找到第一个匹配就跳出）
    """
    if not s or not word_dict:
        return False
    
    word_set = set(word_dict)
    dp = [False] * (len(s) + 1)
    dp[0] = True
    
    for i in range(1, len(s) + 1):
        for j in range(i - 1, -1, -1):
            if dp[j] and s[j:i] in word_set:
                dp[i] = True
                break
    
    return dp[len(s)]


def word_break_memoization(s: str, word_dict: List[str]) -> bool:
    """
    记忆化搜索（递归 + 缓存）
    """
    if not s or not word_dict:
        return False
    
    word_set = set(word_dict)
    memo = {}
    
    def can_break(start: int) -> bool:
        if start == len(s):
            return True
        
        if start in memo:
            return memo[start]
        
        for end in range(start + 1, len(s) + 1):
            if s[start:end] in word_set and can_break(end):
                memo[start] = True
                return True
        
        memo[start] = False
        return False
    
    return can_break(0)


class TestWordBreak(unittest.TestCase):

    def setUp(self):
        """在每个测试方法执行前准备测试数据"""
        self.functions = [
            word_break,
            word_break_optimized,
            word_break_memoization
        ]
        self.function_names = [
            "word_break (DP 正向)",
            "word_break_optimized (DP 反向)",
            "word_break_memoization (记忆化搜索)"
        ]

    def assertAllFunctions(self, s: str, word_dict: List[str], expected: bool):
        """辅助方法：验证所有实现函数的结果"""
        for func, name in zip(self.functions, self.function_names):
            with self.subTest(function=name, s=s, word_dict=word_dict):
                result = func(s, word_dict)
                self.assertEqual(result, expected,
                               f"Function: {name}\n"
                               f"Input: s='{s}', word_dict={word_dict}\n"
                               f"Expected: {expected}\n"
                               f"Got: {result}")

    def test_example_1(self):
        """测试示例1：leetcode"""
        self.assertAllFunctions("leetcode", ["leet", "code"], True)

    def test_example_2(self):
        """测试示例2：applepenapple（单词可重复使用）"""
        self.assertAllFunctions("applepenapple", ["apple", "pen"], True)

    def test_example_3(self):
        """测试示例3：catsandog（无法拆分）"""
        self.assertAllFunctions("catsandog", ["cats", "dog", "sand", "and", "cat"], False)

    def test_single_word_match(self):
        """测试单个单词完全匹配"""
        self.assertAllFunctions("hello", ["hello"], True)

    def test_single_word_no_match(self):
        """测试单个单词不匹配"""
        self.assertAllFunctions("hello", ["world"], False)

    def test_empty_string(self):
        """测试空字符串"""
        self.assertAllFunctions("", ["a", "b"], False)

    def test_empty_dict(self):
        """测试空字典"""
        self.assertAllFunctions("abc", [], False)

    def test_empty_string_and_dict(self):
        """测试空字符串和空字典"""
        self.assertAllFunctions("", [], False)

    def test_word_reuse_multiple_times(self):
        """测试单词多次重复使用"""
        self.assertAllFunctions("aaaaaa", ["a", "aa", "aaa"], True)

    def test_overlapping_words(self):
        """测试重叠单词"""
        self.assertAllFunctions("aaaa", ["aa", "aaa"], True)

    def test_prefix_not_in_dict(self):
        """测试前缀不在字典中"""
        self.assertAllFunctions("abcd", ["abc", "d", "cd"], True)

    def test_suffix_not_in_dict(self):
        """测试后缀不在字典中"""
        self.assertAllFunctions("abcd", ["a", "b", "c", "d"], True)

    def test_middle_word_not_in_dict(self):
        """测试中间部分不在字典中"""
        self.assertAllFunctions("abcdef", ["abc", "def"], True)

    def test_multiple_valid_segmentations(self):
        """测试多种有效拆分方式"""
        self.assertAllFunctions("catsanddog", ["cat", "cats", "and", "sand", "dog"], True)

    def test_similar_words(self):
        """测试相似单词（前缀关系）"""
        self.assertAllFunctions("pineapple", ["pine", "apple", "pineapple"], True)

    def test_no_valid_segmentation(self):
        """测试完全无法拆分"""
        self.assertAllFunctions("abcd", ["ab", "cdx"], False)

    def test_long_string_repeated_pattern(self):
        """测试长字符串重复模式"""
        self.assertAllFunctions("ab" * 50, ["ab"], True)

    def test_long_string_with_failure(self):
        """测试长字符串无法拆分"""
        self.assertAllFunctions("a" * 100 + "b", ["a"], False)

    def test_single_char_string(self):
        """测试单字符字符串"""
        self.assertAllFunctions("a", ["a"], True)
        self.assertAllFunctions("a", ["b"], False)

    def test_single_char_dict(self):
        """测试单字符字典"""
        self.assertAllFunctions("abc", ["a", "b", "c"], True)

    def test_dict_word_longer_than_string(self):
        """测试字典单词比字符串长"""
        self.assertAllFunctions("a", ["abc"], False)

    def test_all_words_same_length(self):
        """测试所有单词长度相同"""
        self.assertAllFunctions("abcxyz", ["abc", "xyz"], True)

    def test_all_words_different_length(self):
        """测试所有单词长度不同"""
        self.assertAllFunctions("abcdef", ["a", "bc", "def"], True)

    def test_dict_contains_empty_string(self):
        """测试字典包含空字符串（根据约束不会出现，但测试健壮性）"""
        self.assertAllFunctions("abc", ["", "abc"], True)

    def test_string_contains_repeated_substring(self):
        """测试字符串包含重复子串"""
        self.assertAllFunctions("ababab", ["ab", "aba"], True)

    def test_boundary_max_length(self):
        """测试接近最大长度约束"""
        # s.length <= 300, wordDict[i].length <= 20
        long_word = "a" * 20
        s = long_word * 15  # 300 characters
        word_dict = [long_word]
        self.assertAllFunctions(s, word_dict, True)

    def test_result_type(self):
        """测试返回值类型"""
        for func, name in zip(self.functions, self.function_names):
            with self.subTest(function=name):
                result = func("abc", ["abc"])
                self.assertIsInstance(result, bool, f"Function {name} should return bool")


def print_segmentation_info(s: str, word_dict: List[str]):
    """辅助函数：打印拆分信息"""
    print(f"\n字符串: '{s}'")
    print(f"字典: {word_dict}")
    print(f"word_break: {word_break(s, word_dict)}")
    print(f"word_break_optimized: {word_break_optimized(s, word_dict)}")
    print(f"word_break_memoization: {word_break_memoization(s, word_dict)}")


def run_manual_demo():
    """手动演示运行效果"""
    print("=" * 60)
    print("Word Break (单词拆分) 测试演示")
    print("=" * 60)

    test_cases = [
        ("leetcode", ["leet", "code"]),
        ("applepenapple", ["apple", "pen"]),
        ("catsandog", ["cats", "dog", "sand", "and", "cat"]),
        ("aaaaaa", ["a", "aa", "aaa"]),
        ("pineapple", ["pine", "apple", "pineapple"]),
    ]

    for s, word_dict in test_cases:
        print_segmentation_info(s, word_dict)
        print("-" * 40)


if __name__ == "__main__":
    # 先运行演示
    run_manual_demo()

    # 再运行单元测试
    print("\n运行单元测试...")
    print("=" * 60)
    unittest.main(verbosity=2)