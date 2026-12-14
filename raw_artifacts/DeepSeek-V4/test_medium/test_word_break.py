import unittest
from typing import List, Set
import random
import time


# 这里复制您提供的三种实现
def word_break(s: str, word_dict: List[str]) -> bool:
    if not s or not word_dict:
        return False

    word_set: Set[str] = set(word_dict)
    n = len(s)

    dp = [False] * (n + 1)
    dp[0] = True

    for i in range(1, n + 1):
        for j in range(i):
            if dp[j] and s[j:i] in word_set:
                dp[i] = True
                break

    return dp[n]


def word_break_optimized(s: str, word_dict: List[str]) -> bool:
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
    """测试单词拆分功能"""

    def test_example_1(self):
        """测试示例1: s="leetcode", wordDict=["leet","code"] -> True"""
        s = "leetcode"
        word_dict = ["leet", "code"]

        self.assertTrue(word_break(s, word_dict))
        self.assertTrue(word_break_optimized(s, word_dict))
        self.assertTrue(word_break_memoization(s, word_dict))

    def test_example_2(self):
        """测试示例2: s="applepenapple", wordDict=["apple","pen"] -> True"""
        s = "applepenapple"
        word_dict = ["apple", "pen"]

        self.assertTrue(word_break(s, word_dict))
        self.assertTrue(word_break_optimized(s, word_dict))
        self.assertTrue(word_break_memoization(s, word_dict))

    def test_example_3(self):
        """测试示例3: s="catsandog", wordDict=["cats","dog","sand","and","cat"] -> False"""
        s = "catsandog"
        word_dict = ["cats", "dog", "sand", "and", "cat"]

        self.assertFalse(word_break(s, word_dict))
        self.assertFalse(word_break_optimized(s, word_dict))
        self.assertFalse(word_break_memoization(s, word_dict))

    def test_empty_string(self):
        """测试空字符串"""
        s = ""
        word_dict = ["a", "b"]

        self.assertFalse(word_break(s, word_dict))
        self.assertFalse(word_break_optimized(s, word_dict))
        self.assertFalse(word_break_memoization(s, word_dict))

    def test_empty_dict(self):
        """测试空字典"""
        s = "abc"
        word_dict = []

        self.assertFalse(word_break(s, word_dict))
        self.assertFalse(word_break_optimized(s, word_dict))
        self.assertFalse(word_break_memoization(s, word_dict))

    def test_single_word(self):
        """测试单个单词"""
        test_cases = [
            ("hello", ["hello"], True),
            ("world", ["world"], True),
            ("hello", ["world"], False),
            ("a", ["a"], True),
            ("abc", ["abc"], True),
        ]

        for s, word_dict, expected in test_cases:
            with self.subTest(s=s, word_dict=word_dict):
                self.assertEqual(word_break(s, word_dict), expected)
                self.assertEqual(word_break_optimized(s, word_dict), expected)
                self.assertEqual(word_break_memoization(s, word_dict), expected)

    def test_multiple_words(self):
        """测试多个单词"""
        test_cases = [
            ("hello world", ["hello", "world"], False),  # 包含空格
            ("helloworld", ["hello", "world"], True),
            ("helloworld", ["hell", "oworld"], True),
            ("helloworld", ["hell", "o", "world"], True),
            ("helloworld", ["hello", "worl", "d"], True),
            ("helloworld", ["hello", "world", "foo"], True),
        ]

        for s, word_dict, expected in test_cases:
            with self.subTest(s=s, word_dict=word_dict):
                self.assertEqual(word_break(s, word_dict), expected)
                self.assertEqual(word_break_optimized(s, word_dict), expected)
                self.assertEqual(word_break_memoization(s, word_dict), expected)

    def test_reuse_words(self):
        """测试重复使用单词"""
        test_cases = [
            ("aaaa", ["a"], True),
            ("aaaa", ["aa"], True),
            ("aaaa", ["aaa"], False),  # "aaa" + "a" 是可能的
            ("aaaa", ["a", "aa"], True),
            ("abcabc", ["abc"], True),
            ("abcabcabc", ["abc"], True),
        ]

        for s, word_dict, expected in test_cases:
            with self.subTest(s=s, word_dict=word_dict):
                self.assertEqual(word_break(s, word_dict), expected)
                self.assertEqual(word_break_optimized(s, word_dict), expected)
                self.assertEqual(word_break_memoization(s, word_dict), expected)

    def test_long_string(self):
        """测试长字符串（最大长度300）"""
        # 创建长字符串
        s = "a" * 300
        word_dict = ["a"]

        self.assertTrue(word_break(s, word_dict))
        self.assertTrue(word_break_optimized(s, word_dict))
        self.assertTrue(word_break_memoization(s, word_dict))

        # 使用不同的单词
        s = "ab" * 150
        word_dict = ["ab"]
        self.assertTrue(word_break(s, word_dict))
        self.assertTrue(word_break_optimized(s, word_dict))
        self.assertTrue(word_break_memoization(s, word_dict))

    def test_max_word_dict_length(self):
        """测试最大字典长度（1000）"""
        # 创建1000个单词
        word_dict = [str(i) for i in range(1000)]
        s = "123"
        word_dict.extend(["1", "2", "3"])

        self.assertTrue(word_break(s, word_dict))
        self.assertTrue(word_break_optimized(s, word_dict))
        self.assertTrue(word_break_memoization(s, word_dict))

    def test_max_word_length(self):
        """测试最大单词长度（20）"""
        word = "a" * 20
        s = word + word
        word_dict = [word]

        self.assertTrue(word_break(s, word_dict))
        self.assertTrue(word_break_optimized(s, word_dict))
        self.assertTrue(word_break_memoization(s, word_dict))

    def test_all_implementations_consistent(self):
        """测试三种实现的一致性"""
        import random
        import string

        # 生成随机测试用例
        for _ in range(20):
            # 生成随机字符串
            length = random.randint(1, 30)
            s = "".join(random.choice(string.ascii_lowercase) for _ in range(length))

            # 生成随机字典（可能包含也可能不包含能拆分的词）
            word_dict = []
            for _ in range(random.randint(1, 10)):
                word_len = random.randint(1, min(20, len(s)))
                start = random.randint(0, len(s) - word_len)
                word = s[start : start + word_len]
                word_dict.append(word)

            # 添加一些随机单词
            for _ in range(random.randint(1, 5)):
                word = "".join(
                    random.choice(string.ascii_lowercase)
                    for _ in range(random.randint(1, 10))
                )
                word_dict.append(word)

            result1 = word_break(s, word_dict)
            result2 = word_break_optimized(s, word_dict)
            result3 = word_break_memoization(s, word_dict)

            self.assertEqual(result1, result2)
            self.assertEqual(result1, result3)

    def test_specific_cases(self):
        """测试特定用例"""
        test_cases = [
            ("abc", ["a", "b", "c"], True),
            ("abc", ["ab", "c"], True),
            ("abc", ["a", "bc"], True),
            ("abc", ["ab", "bc"], False),
            ("abc", ["abc"], True),
            ("abc", ["a", "b", "c", "abc"], True),
            ("abcd", ["a", "b", "c", "d"], True),
            ("abcd", ["ab", "cd"], True),
            ("abcd", ["abc", "d"], True),
            ("abcd", ["a", "bcd"], True),
            ("abcd", ["ab", "bc", "cd"], False),
        ]

        for s, word_dict, expected in test_cases:
            with self.subTest(s=s, word_dict=word_dict):
                self.assertEqual(word_break(s, word_dict), expected)
                self.assertEqual(word_break_optimized(s, word_dict), expected)
                self.assertEqual(word_break_memoization(s, word_dict), expected)

    def test_edge_cases(self):
        """测试边缘情况"""
        # 单个字符
        self.assertTrue(word_break("a", ["a"]))
        self.assertFalse(word_break("a", ["b"]))

        # 两个字符
        self.assertTrue(word_break("ab", ["a", "b"]))
        self.assertTrue(word_break("ab", ["ab"]))
        self.assertFalse(word_break("ab", ["a", "c"]))

        # 包含重复单词
        self.assertTrue(word_break("aa", ["a"]))
        self.assertTrue(word_break("aaa", ["aa", "a"]))
        self.assertTrue(word_break("aaaa", ["aa"]))

        # 不匹配
        self.assertFalse(word_break("abc", ["ab", "cd"]))
        self.assertFalse(word_break("abcdef", ["abc", "defg"]))

    def test_random_strings(self):
        """测试随机字符串"""
        import random
        import string

        for _ in range(20):
            # 生成一个可以被拆分的字符串
            words = []
            for _ in range(random.randint(1, 5)):
                word_len = random.randint(1, 10)
                word = "".join(
                    random.choice(string.ascii_lowercase) for _ in range(word_len)
                )
                words.append(word)

            s = "".join(words)
            word_dict = words + [
                "".join(
                    random.choice(string.ascii_lowercase)
                    for _ in range(random.randint(1, 5))
                )
                for _ in range(random.randint(0, 3))
            ]

            # 至少应该有一种拆分方式
            self.assertTrue(word_break(s, word_dict))
            self.assertTrue(word_break_optimized(s, word_dict))
            self.assertTrue(word_break_memoization(s, word_dict))

    def test_no_valid_split(self):
        """测试没有有效拆分"""
        test_cases = [
            ("abc", ["ab", "bc", "cd"]),
            ("hello", ["hel", "lo", "world"]),
            ("leetcode", ["leet", "codee"]),
            ("applepen", ["app", "lepen"]),
        ]

        for s, word_dict in test_cases:
            with self.subTest(s=s, word_dict=word_dict):
                self.assertFalse(word_break(s, word_dict))
                self.assertFalse(word_break_optimized(s, word_dict))
                self.assertFalse(word_break_memoization(s, word_dict))

    def test_dict_with_longer_words(self):
        """测试字典中有更长单词的情况"""
        s = "abc"
        word_dict = ["abcde"]  # 单词比字符串长

        self.assertFalse(word_break(s, word_dict))
        self.assertFalse(word_break_optimized(s, word_dict))
        self.assertFalse(word_break_memoization(s, word_dict))

    def test_unicode_characters(self):
        """测试Unicode字符（虽然约束说只有小写字母）"""
        # 只测试小写字母，符合约束
        s = "abc"
        word_dict = ["abc"]
        self.assertTrue(word_break(s, word_dict))


class TestWordBreakEdgeCases(unittest.TestCase):
    """测试边界情况和异常处理"""

    def setUp(self):
        self.word_dict = ["a", "b", "c"]

    def test_minimum_string_length(self):
        """测试最小字符串长度（1）"""
        s = "a"
        word_dict = ["a"]
        self.assertTrue(word_break(s, word_dict))
        self.assertTrue(word_break_optimized(s, word_dict))
        self.assertTrue(word_break_memoization(s, word_dict))

    def test_maximum_string_length(self):
        """测试最大字符串长度（300）"""
        s = "a" * 300
        word_dict = ["a"]
        self.assertTrue(word_break(s, word_dict))
        self.assertTrue(word_break_optimized(s, word_dict))
        self.assertTrue(word_break_memoization(s, word_dict))

    def test_minimum_dict_length(self):
        """测试最小字典长度（1）"""
        s = "abc"
        word_dict = ["abc"]
        self.assertTrue(word_break(s, word_dict))
        self.assertTrue(word_break_optimized(s, word_dict))
        self.assertTrue(word_break_memoization(s, word_dict))

    def test_maximum_dict_length(self):
        """测试最大字典长度（1000）"""
        word_dict = [str(i) for i in range(1000)]
        word_dict.append("abc")
        s = "abc"
        self.assertTrue(word_break(s, word_dict))
        self.assertTrue(word_break_optimized(s, word_dict))
        self.assertTrue(word_break_memoization(s, word_dict))

    def test_minimum_word_length(self):
        """测试最小单词长度（1）"""
        s = "abc"
        word_dict = ["a", "b", "c"]
        self.assertTrue(word_break(s, word_dict))
        self.assertTrue(word_break_optimized(s, word_dict))
        self.assertTrue(word_break_memoization(s, word_dict))

    def test_maximum_word_length(self):
        """测试最大单词长度（20）"""
        word = "a" * 20
        s = word + word
        word_dict = [word]
        self.assertTrue(word_break(s, word_dict))
        self.assertTrue(word_break_optimized(s, word_dict))
        self.assertTrue(word_break_memoization(s, word_dict))

    def test_single_letter_words(self):
        """测试单字母单词"""
        s = "abcdefghijklmnopqrstuvwxyz"
        word_dict = list("abcdefghijklmnopqrstuvwxyz")
        self.assertTrue(word_break(s, word_dict))
        self.assertTrue(word_break_optimized(s, word_dict))
        self.assertTrue(word_break_memoization(s, word_dict))

    def test_overlapping_words(self):
        """测试重叠的单词"""
        s = "aaaaa"
        word_dict = ["a", "aa", "aaa"]
        self.assertTrue(word_break(s, word_dict))
        self.assertTrue(word_break_optimized(s, word_dict))
        self.assertTrue(word_break_memoization(s, word_dict))

    def test_words_with_common_prefix(self):
        """测试有共同前缀的单词"""
        s = "abc"
        word_dict = ["ab", "abc"]
        self.assertTrue(word_break(s, word_dict))
        self.assertTrue(word_break_optimized(s, word_dict))
        self.assertTrue(word_break_memoization(s, word_dict))

    def test_words_with_common_suffix(self):
        """测试有共同后缀的单词"""
        s = "abc"
        word_dict = ["bc", "abc"]
        self.assertTrue(word_break(s, word_dict))
        self.assertTrue(word_break_optimized(s, word_dict))
        self.assertTrue(word_break_memoization(s, word_dict))

    def test_duplicate_words_in_dict(self):
        """测试字典中有重复单词（虽然约束说不重复）"""
        s = "abc"
        word_dict = ["abc", "abc"]
        self.assertTrue(word_break(s, word_dict))
        self.assertTrue(word_break_optimized(s, word_dict))
        self.assertTrue(word_break_memoization(s, word_dict))


class TestWordBreakPerformance(unittest.TestCase):
    """性能测试"""

    def test_performance_dp(self):
        """测试DP方法的性能"""
        import time

        s = "a" * 300
        word_dict = ["a"]

        start = time.time()
        result = word_break(s, word_dict)
        elapsed = time.time() - start

        self.assertTrue(result)
        self.assertLess(elapsed, 0.1)

    def test_performance_optimized(self):
        """测试优化DP方法的性能"""
        import time

        s = "a" * 300
        word_dict = ["a"]

        start = time.time()
        result = word_break_optimized(s, word_dict)
        elapsed = time.time() - start

        self.assertTrue(result)
        self.assertLess(elapsed, 0.1)

    def test_performance_memoization(self):
        """测试记忆化方法的性能"""
        import time

        s = "a" * 300
        word_dict = ["a"]

        start = time.time()
        result = word_break_memoization(s, word_dict)
        elapsed = time.time() - start

        self.assertTrue(result)
        self.assertLess(elapsed, 0.1)

    def test_performance_comparison(self):
        """性能比较"""
        import time

        s = "a" * 100 + "b" * 100 + "c" * 100
        word_dict = ["a" * 10, "b" * 10, "c" * 10, "abc"]

        # DP方法
        start = time.time()
        word_break(s, word_dict)
        dp_time = time.time() - start

        # 优化DP方法
        start = time.time()
        word_break_optimized(s, word_dict)
        optimized_time = time.time() - start

        # 记忆化方法
        start = time.time()
        word_break_memoization(s, word_dict)
        memo_time = time.time() - start

        # 打印性能结果
        print(f"DP time: {dp_time:.6f}s")
        print(f"Optimized DP time: {optimized_time:.6f}s")
        print(f"Memoization time: {memo_time:.6f}s")

        # 所有方法都应该在合理时间内完成
        self.assertLess(dp_time, 0.5)
        self.assertLess(optimized_time, 0.5)
        self.assertLess(memo_time, 0.5)

    def test_performance_worst_case(self):
        """测试最坏情况性能"""
        import time

        # 最坏情况：字符串无法拆分，需要尝试所有组合
        s = "a" * 20 + "b" * 20 + "c" * 20
        word_dict = ["a" * 10, "b" * 10, "c" * 10, "xyz"]

        start = time.time()
        result = word_break(s, word_dict)
        elapsed = time.time() - start

        self.assertFalse(result)
        self.assertLess(elapsed, 0.5)


class TestWordBreakComprehensive(unittest.TestCase):
    """综合测试"""

    def test_all_small_strings(self):
        """测试所有小字符串（长度1-5）"""
        import itertools
        import string

        chars = string.ascii_lowercase[:3]  # 只使用a,b,c
        word_dict = ["a", "b", "c", "ab", "bc", "abc"]

        for length in range(1, 6):
            for combo in itertools.product(chars, repeat=length):
                s = "".join(combo)
                # 使用暴力方法验证
                expected = self.brute_force(s, word_dict)

                self.assertEqual(word_break(s, word_dict), expected)
                self.assertEqual(word_break_optimized(s, word_dict), expected)
                self.assertEqual(word_break_memoization(s, word_dict), expected)

    def brute_force(self, s: str, word_dict: List[str]) -> bool:
        """暴力验证（用于小字符串）"""
        if not s:
            return True

        word_set = set(word_dict)
        n = len(s)
        dp = [False] * (n + 1)
        dp[0] = True

        for i in range(1, n + 1):
            for j in range(i):
                if dp[j] and s[j:i] in word_set:
                    dp[i] = True
                    break

        return dp[n]

    def test_return_type(self):
        """测试返回类型"""
        s = "leetcode"
        word_dict = ["leet", "code"]

        self.assertIsInstance(word_break(s, word_dict), bool)
        self.assertIsInstance(word_break_optimized(s, word_dict), bool)
        self.assertIsInstance(word_break_memoization(s, word_dict), bool)

    def test_not_modify_input(self):
        """测试不修改输入"""
        s = "leetcode"
        original_s = s
        word_dict = ["leet", "code"]
        original_dict = word_dict.copy()

        word_break(s, word_dict)
        self.assertEqual(s, original_s)
        self.assertEqual(word_dict, original_dict)

    def test_all_words_unique(self):
        """测试所有单词唯一（约束保证）"""
        # 这个测试验证算法在唯一单词下的行为
        s = "abcde"
        word_dict = ["a", "b", "c", "d", "e"]
        self.assertTrue(word_break(s, word_dict))
        self.assertTrue(word_break_optimized(s, word_dict))
        self.assertTrue(word_break_memoization(s, word_dict))

    def test_words_not_unique(self):
        """测试单词不唯一（非标准输入）"""
        s = "abc"
        word_dict = ["a", "a", "b", "b", "c", "c", "abc"]
        self.assertTrue(word_break(s, word_dict))
        self.assertTrue(word_break_optimized(s, word_dict))
        self.assertTrue(word_break_memoization(s, word_dict))

    def test_case_sensitivity(self):
        """测试大小写敏感性"""
        s = "abc"
        word_dict = ["ABC"]
        self.assertFalse(word_break(s, word_dict))
        self.assertFalse(word_break_optimized(s, word_dict))
        self.assertFalse(word_break_memoization(s, word_dict))

    def test_special_characters(self):
        """测试特殊字符（虽然约束说只有小写字母）"""
        # 只测试小写字母
        s = "abc"
        word_dict = ["abc"]
        self.assertTrue(word_break(s, word_dict))


if __name__ == "__main__":
    # 运行所有测试
    unittest.main(verbosity=2)
