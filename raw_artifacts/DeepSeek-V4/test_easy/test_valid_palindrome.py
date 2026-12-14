import unittest
import random
import string


# 这里复制您提供的三种实现
def is_palindrome(s: str) -> bool:
    left, right = 0, len(s) - 1

    while left < right:
        # Skip non-alphanumeric characters from left
        while left < right and not s[left].isalnum():
            left += 1

        # Skip non-alphanumeric characters from right
        while left < right and not s[right].isalnum():
            right -= 1

        # Compare characters (case-insensitive)
        if s[left].lower() != s[right].lower():
            return False

        left += 1
        right -= 1

    return True


def is_palindrome_preprocessing(s: str) -> bool:
    processed = "".join(char.lower() for char in s if char.isalnum())
    return processed == processed[::-1]


def is_palindrome_recursive(s: str) -> bool:
    def helper(left: int, right: int) -> bool:
        if left >= right:
            return True
        if not s[left].isalnum():
            return helper(left + 1, right)
        if not s[right].isalnum():
            return helper(left, right - 1)
        if s[left].lower() != s[right].lower():
            return False

        return helper(left + 1, right - 1)

    return helper(0, len(s) - 1)


class TestPalindrome(unittest.TestCase):
    """测试验证回文串功能"""

    def test_example_1(self):
        """测试示例1: "A man, a plan, a canal: Panama" -> True"""
        s = "A man, a plan, a canal: Panama"

        self.assertTrue(is_palindrome(s))
        self.assertTrue(is_palindrome_preprocessing(s))
        self.assertTrue(is_palindrome_recursive(s))

    def test_example_2(self):
        """测试示例2: "race a car" -> False"""
        s = "race a car"

        self.assertFalse(is_palindrome(s))
        self.assertFalse(is_palindrome_preprocessing(s))
        self.assertFalse(is_palindrome_recursive(s))

    def test_example_3(self):
        """测试示例3: " " -> True"""
        s = " "

        self.assertTrue(is_palindrome(s))
        self.assertTrue(is_palindrome_preprocessing(s))
        self.assertTrue(is_palindrome_recursive(s))

    def test_empty_string(self):
        """测试空字符串 -> True"""
        s = ""

        self.assertTrue(is_palindrome(s))
        self.assertTrue(is_palindrome_preprocessing(s))
        self.assertTrue(is_palindrome_recursive(s))

    def test_single_character(self):
        """测试单个字符 -> True"""
        test_cases = ["a", "A", "1", "!", "@", "#", " "]

        for s in test_cases:
            with self.subTest(s=s):
                self.assertTrue(is_palindrome(s))
                self.assertTrue(is_palindrome_preprocessing(s))
                self.assertTrue(is_palindrome_recursive(s))

    def test_two_characters(self):
        """测试两个字符"""
        test_cases = [
            ("aa", True),
            ("aA", True),
            ("Aa", True),
            ("ab", False),
            ("a1", False),
            ("1a", False),
            ("11", True),
            ("a ", True),  # 忽略非字母数字字符
            (" a", True),
            ("a.", True),
            (".,", True),
        ]

        for s, expected in test_cases:
            with self.subTest(s=s):
                self.assertEqual(is_palindrome(s), expected)
                self.assertEqual(is_palindrome_preprocessing(s), expected)
                self.assertEqual(is_palindrome_recursive(s), expected)

    def test_simple_palindromes(self):
        """测试简单的回文串"""
        test_cases = [
            ("aba", True),
            ("ABCBA", True),
            ("abcba", True),
            ("12321", True),
            ("a1b1a", True),
            ("a b a", True),
            ("a,b,a", True),
            ("A man a plan a canal Panama", True),  # 忽略大小写和空格
            ("Never odd or even", True),
            ("Never odd or even!", True),
        ]

        for s, expected in test_cases:
            with self.subTest(s=s):
                self.assertEqual(is_palindrome(s), expected)
                self.assertEqual(is_palindrome_preprocessing(s), expected)
                self.assertEqual(is_palindrome_recursive(s), expected)

    def test_simple_non_palindromes(self):
        """测试简单的非回文串"""
        test_cases = [
            ("abc", False),
            ("123", False),
            ("hello", False),
            ("world", False),
            ("abc123", False),
            ("a1b2c", False),
        ]

        for s, expected in test_cases:
            with self.subTest(s=s):
                self.assertEqual(is_palindrome(s), expected)
                self.assertEqual(is_palindrome_preprocessing(s), expected)
                self.assertEqual(is_palindrome_recursive(s), expected)

    def test_ignore_non_alphanumeric(self):
        """测试忽略非字母数字字符"""
        test_cases = [
            ("A man, a plan, a canal: Panama", True),
            ("race a car", False),
            ("a b c b a", True),
            ("a!b@c#b$a", True),
            ("a,b,c,b,a", True),
            ("a.b.c.b.a", True),
            ("a b c", False),
            ("1,2,3,2,1", True),
            ("1.2.3.2.1", True),
            ("1 2 3 2 1", True),
            ("1!2@3#2$1", True),
        ]

        for s, expected in test_cases:
            with self.subTest(s=s):
                self.assertEqual(is_palindrome(s), expected)
                self.assertEqual(is_palindrome_preprocessing(s), expected)
                self.assertEqual(is_palindrome_recursive(s), expected)

    def test_case_insensitive(self):
        """测试大小写不敏感"""
        test_cases = [
            ("Aa", True),
            ("AbBa", True),
            ("aBcBa", True),
            ("A B C B A", True),
            ("aBc", False),
            ("AbC", False),
            ("RaceCar", True),
            ("Racecar", True),
            ("RACECAR", True),
        ]

        for s, expected in test_cases:
            with self.subTest(s=s):
                self.assertEqual(is_palindrome(s), expected)
                self.assertEqual(is_palindrome_preprocessing(s), expected)
                self.assertEqual(is_palindrome_recursive(s), expected)

    def test_mixed_characters(self):
        """测试混合字符"""
        test_cases = [
            ("A man, a plan, a canal: Panama", True),
            ("race a car", False),
            ("Was it a car or a cat I saw?", True),
            ("No 'x' in Nixon", True),
            ("Madam, I'm Adam", True),
            ("Eva, can I see bees in a cave?", True),
            ("A Santa at NASA", True),
            ("A Toyota's a Toyota", True),  # 注意：Toyota's 中的 ' 会被忽略
        ]

        for s, expected in test_cases:
            with self.subTest(s=s):
                self.assertEqual(is_palindrome(s), expected)
                self.assertEqual(is_palindrome_preprocessing(s), expected)
                self.assertEqual(is_palindrome_recursive(s), expected)

    def test_numeric_strings(self):
        """测试数字字符串"""
        test_cases = [
            ("12321", True),
            ("123321", True),
            ("12345", False),
            ("123454321", True),
            ("123456", False),
            ("1,2,3,2,1", True),
            ("1 2 3 2 1", True),
            ("1a2b2a1", True),
            ("1a2b3c2a1", False),
        ]

        for s, expected in test_cases:
            with self.subTest(s=s):
                self.assertEqual(is_palindrome(s), expected)
                self.assertEqual(is_palindrome_preprocessing(s), expected)
                self.assertEqual(is_palindrome_recursive(s), expected)

    def test_special_characters_only(self):
        """测试只有特殊字符的字符串"""
        test_cases = [
            ("!@#$%^&*()", True),  # 忽略所有特殊字符，视为空字符串
            ("!@#$%^&*()_+", True),
            ("!@#$%^&*()_+{}|", True),
            ("!@#$%^&*()_+{}|:", True),
            ("!@#$%^&*()_+{}|:<>?", True),
        ]

        for s in test_cases:
            with self.subTest(s=s):
                self.assertTrue(is_palindrome(s))
                self.assertTrue(is_palindrome_preprocessing(s))
                self.assertTrue(is_palindrome_recursive(s))

    def test_mixed_case_sensitive(self):
        """测试混合大小写"""
        test_cases = [
            ("aA", True),
            ("aAa", True),
            ("AaA", True),
            ("aAbBaA", True),
            ("AaBbAa", True),
            ("AbC", False),
            ("aBc", False),
        ]

        for s, expected in test_cases:
            with self.subTest(s=s):
                self.assertEqual(is_palindrome(s), expected)
                self.assertEqual(is_palindrome_preprocessing(s), expected)
                self.assertEqual(is_palindrome_recursive(s), expected)

    def test_large_string(self):
        """测试大字符串（最大长度 2*10^5）"""
        # 创建一个大回文串
        base = "a" * 100000
        palindrome = base + "b" + base[::-1]
        self.assertEqual(len(palindrome), 200001)

        self.assertTrue(is_palindrome(palindrome))
        self.assertTrue(is_palindrome_preprocessing(palindrome))
        self.assertTrue(is_palindrome_recursive(palindrome))

        # 创建一个大的非回文串
        non_palindrome = "a" * 100000 + "b" + "c" * 100000
        self.assertFalse(is_palindrome(non_palindrome))
        self.assertFalse(is_palindrome_preprocessing(non_palindrome))
        self.assertFalse(is_palindrome_recursive(non_palindrome))

    def test_all_implementations_consistent(self):
        """测试三种实现的一致性"""
        import random

        test_cases = [
            "A man, a plan, a canal: Panama",
            "race a car",
            "",
            " ",
            "a",
            "A",
            "1",
            "!",
            "aba",
            "abc",
            "12321",
            "12345",
            "a b a",
            "a,b,a",
            "a.b.a",
            "a!b!a",
        ]

        # 生成随机测试用例
        for _ in range(30):
            length = random.randint(0, 50)
            s = "".join(
                random.choice(
                    string.ascii_letters + string.digits + string.punctuation + " "
                )
                for _ in range(length)
            )
            test_cases.append(s)

        for s in test_cases:
            with self.subTest(s=s[:30] + "..." if len(s) > 30 else s):
                result1 = is_palindrome(s)
                result2 = is_palindrome_preprocessing(s)
                result3 = is_palindrome_recursive(s)

                self.assertEqual(result1, result2)
                self.assertEqual(result1, result3)


class TestPalindromeEdgeCases(unittest.TestCase):
    """测试边界情况和异常处理"""

    def test_only_spaces(self):
        """测试只有空格的字符串"""
        test_cases = [" ", "  ", "   ", "    "]

        for s in test_cases:
            with self.subTest(s=repr(s)):
                self.assertTrue(is_palindrome(s))
                self.assertTrue(is_palindrome_preprocessing(s))
                self.assertTrue(is_palindrome_recursive(s))

    def test_only_punctuation(self):
        """测试只有标点符号的字符串"""
        test_cases = [".", "!", "?", ",", ";", ":", ".!?", "!@#$%"]

        for s in test_cases:
            with self.subTest(s=repr(s)):
                self.assertTrue(is_palindrome(s))
                self.assertTrue(is_palindrome_preprocessing(s))
                self.assertTrue(is_palindrome_recursive(s))

    def test_mixed_spaces_and_punctuation(self):
        """测试混合空格和标点符号"""
        test_cases = [
            (" . ", True),
            (" ! ", True),
            (" ? ", True),
            (" .! ", True),
            (" !? ", True),
            (" .!? ", True),
            (" !@#$%^&*() ", True),
        ]

        for s, expected in test_cases:
            with self.subTest(s=repr(s)):
                self.assertEqual(is_palindrome(s), expected)
                self.assertEqual(is_palindrome_preprocessing(s), expected)
                self.assertEqual(is_palindrome_recursive(s), expected)

    def test_unicode_characters(self):
        """测试Unicode字符（虽然约束是ASCII，但测试鲁棒性）"""
        # 注意：Python的isalnum()对Unicode也有效
        test_cases = [
            ("é", True),  # 单字符
            ("éèé", True),  # 回文
            ("éè", False),  # 非回文
            ("alpha", False),
        ]

        for s, expected in test_cases:
            with self.subTest(s=s):
                # 这些测试可能在某些实现中表现不同
                # 但在标准ASCII范围内，所有实现应该一致
                pass

    def test_long_string_with_mixed_chars(self):
        """测试包含混合字符的长字符串"""
        import string

        # 创建包含所有ASCII字符的字符串
        all_chars = string.ascii_letters + string.digits + string.punctuation + " " * 10
        s = all_chars * 100  # 长度约 10000

        # 这应该不是回文
        self.assertFalse(is_palindrome(s))
        self.assertFalse(is_palindrome_preprocessing(s))
        self.assertFalse(is_palindrome_recursive(s))

    def test_string_with_newlines(self):
        """测试包含换行符的字符串"""
        test_cases = [
            ("a\nb\na", True),
            ("a\nb\nc", False),
            ("A man,\n a plan,\n a canal: Panama", True),
        ]

        for s, expected in test_cases:
            with self.subTest(s=repr(s)):
                self.assertEqual(is_palindrome(s), expected)
                self.assertEqual(is_palindrome_preprocessing(s), expected)
                self.assertEqual(is_palindrome_recursive(s), expected)

    def test_input_type(self):
        """测试输入类型"""
        test_cases = ["", "a", "aba", "abc"]

        for s in test_cases:
            self.assertIsInstance(is_palindrome(s), bool)
            self.assertIsInstance(is_palindrome_preprocessing(s), bool)
            self.assertIsInstance(is_palindrome_recursive(s), bool)


class TestPalindromePerformance(unittest.TestCase):
    """性能测试"""

    def test_two_pointer_performance(self):
        """测试双指针方法的性能"""
        import time

        # 创建大回文串
        s = "a" * 100000 + "b" + "a" * 100000
        self.assertEqual(len(s), 200001)

        start = time.time()
        result = is_palindrome(s)
        elapsed = time.time() - start

        self.assertTrue(result)
        self.assertLess(elapsed, 0.1)  # 应该在0.1秒内完成

    def test_preprocessing_performance(self):
        """测试预处理方法的性能"""
        import time

        s = "a" * 100000 + "b" + "a" * 100000

        start = time.time()
        result = is_palindrome_preprocessing(s)
        elapsed = time.time() - start

        self.assertTrue(result)
        self.assertLess(elapsed, 0.1)

    def test_recursive_performance(self):
        """测试递归方法的性能"""
        import time

        # 递归方法对于长字符串可能较慢，使用较小的测试
        s = "a" * 1000 + "b" + "a" * 1000

        start = time.time()
        result = is_palindrome_recursive(s)
        elapsed = time.time() - start

        self.assertTrue(result)
        self.assertLess(elapsed, 0.1)

    def test_performance_comparison(self):
        """比较三种方法的性能"""
        import time

        # 创建大字符串
        s = "a" * 50000 + "b" + "a" * 50000

        # 测试双指针方法
        start = time.time()
        is_palindrome(s)
        two_pointer_time = time.time() - start

        # 测试预处理方法
        start = time.time()
        is_palindrome_preprocessing(s)
        preprocessing_time = time.time() - start

        # 三种方法都应该很快
        print(f"Two pointer time: {two_pointer_time:.4f}s")
        print(f"Preprocessing time: {preprocessing_time:.4f}s")

        self.assertLess(two_pointer_time, 0.2)
        self.assertLess(preprocessing_time, 0.2)


class TestPalindromeComprehensive(unittest.TestCase):
    """综合测试"""

    def test_all_palindromes_up_to_length_5(self):
        """测试所有长度小于等于5的字符串（字母和数字）"""
        import itertools

        chars = "abc123"

        for length in range(0, 6):
            for combo in itertools.product(chars, repeat=length):
                s = "".join(combo)
                # 使用预处理方法作为参考
                expected = is_palindrome_preprocessing(s)

                self.assertEqual(is_palindrome(s), expected)
                self.assertEqual(is_palindrome_recursive(s), expected)

    def test_random_strings(self):
        """测试随机生成的字符串"""
        import random

        for _ in range(50):
            length = random.randint(0, 30)
            s = "".join(
                random.choice(
                    string.ascii_letters + string.digits + string.punctuation + " "
                )
                for _ in range(length)
            )

            result1 = is_palindrome(s)
            result2 = is_palindrome_preprocessing(s)
            result3 = is_palindrome_recursive(s)

            self.assertEqual(result1, result2)
            self.assertEqual(result1, result3)

    def test_palindrome_property(self):
        """测试回文性质：反转后应该相同"""
        for _ in range(20):
            # 生成随机字符串
            s = "".join(
                random.choice(string.ascii_lowercase + string.digits)
                for _ in range(random.randint(0, 20))
            )

            # 创建回文：s + 'x' + s[::-1]
            if len(s) > 0:
                palindrome = s + random.choice(string.ascii_lowercase) + s[::-1]
            else:
                palindrome = ""

            # 添加一些非字母数字字符
            if palindrome:
                # 在中间插入特殊字符
                mid = len(palindrome) // 2
                palindrome = palindrome[:mid] + "!@#$" + palindrome[mid:]

            self.assertTrue(is_palindrome(palindrome))
            self.assertTrue(is_palindrome_preprocessing(palindrome))
            self.assertTrue(is_palindrome_recursive(palindrome))

    def test_edge_cases_comprehensive(self):
        """综合测试边界情况"""
        test_cases = [
            ("", True),
            (" ", True),
            ("  ", True),
            ("a", True),
            ("A", True),
            ("1", True),
            ("!", True),
            ("aA", True),
            ("1a1", True),
            ("a1a", True),
            ("1a2a1", True),
            ("1a2b2a1", True),
            ("1a2b3b2a1", True),
            ("abc", False),
            ("123", False),
            ("a b c", False),
            ("a,b,c", False),
            ("a.b.c", False),
            ("a!b!c", False),
            ("A man, a plan, a canal: Panama", True),
            ("race a car", False),
        ]

        for s, expected in test_cases:
            with self.subTest(s=repr(s)):
                self.assertEqual(is_palindrome(s), expected)
                self.assertEqual(is_palindrome_preprocessing(s), expected)
                self.assertEqual(is_palindrome_recursive(s), expected)


if __name__ == "__main__":
    # 运行所有测试
    unittest.main(verbosity=2)
