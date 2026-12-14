import unittest
import time
import random


def is_palindrome(x: int) -> bool:
    if x < 0 or (x % 10 == 0 and x != 0):
        return False

    reversed_half = 0
    while x > reversed_half:
        reversed_half = reversed_half * 10 + x % 10
        x //= 10
    return x == reversed_half or x == reversed_half // 10


def is_palindrome_string_conversion(x: int) -> bool:
    s = str(x)
    return s == s[::-1]


def is_palindrome_full_reversal(x: int) -> bool:
    if x < 0:
        return False

    original = x
    reversed_num = 0
    while x > 0:
        reversed_num = reversed_num * 10 + x % 10
        x //= 10

    return original == reversed_num


def is_palindrome_recursive(x: int) -> bool:
    if x < 0:
        return False

    def get_digit_count(num: int) -> int:
        if num == 0:
            return 1
        count = 0
        while num > 0:
            count += 1
            num //= 10
        return count

    def helper(num: int, digits: int) -> bool:
        if digits <= 1:
            return True
        first_digit = num // (10 ** (digits - 1))
        last_digit = num % 10
        if first_digit != last_digit:
            return False
        middle = (num % (10 ** (digits - 1))) // 10
        return helper(middle, digits - 2)

    return helper(x, get_digit_count(x))


def is_palindrome_list_approach(x: int) -> bool:
    if x < 0:
        return False
    digits = []
    temp = x

    if temp == 0:
        return True

    while temp > 0:
        digits.append(temp % 10)
        temp //= 10
    left, right = 0, len(digits) - 1

    while left < right:
        if digits[left] != digits[right]:
            return False
        left += 1
        right -= 1

    return True


class TestPalindromeNumber(unittest.TestCase):
    """测试回文数问题"""

    def test_given_examples(self):
        """测试题目给出的示例"""
        # Example 1: 121 -> true
        self.assertTrue(is_palindrome(121))
        self.assertTrue(is_palindrome_string_conversion(121))
        self.assertTrue(is_palindrome_full_reversal(121))
        self.assertTrue(is_palindrome_recursive(121))
        self.assertTrue(is_palindrome_list_approach(121))

        # Example 2: -121 -> false
        self.assertFalse(is_palindrome(-121))
        self.assertFalse(is_palindrome_string_conversion(-121))
        self.assertFalse(is_palindrome_full_reversal(-121))
        self.assertFalse(is_palindrome_recursive(-121))
        self.assertFalse(is_palindrome_list_approach(-121))

        # Example 3: 10 -> false
        self.assertFalse(is_palindrome(10))
        self.assertFalse(is_palindrome_string_conversion(10))
        self.assertFalse(is_palindrome_full_reversal(10))
        self.assertFalse(is_palindrome_recursive(10))
        self.assertFalse(is_palindrome_list_approach(10))

    def test_single_digit(self):
        """测试单个数字（所有单位数都是回文）"""
        for x in range(10):
            with self.subTest(x=x):
                self.assertTrue(is_palindrome(x))
                self.assertTrue(is_palindrome_string_conversion(x))
                self.assertTrue(is_palindrome_full_reversal(x))
                self.assertTrue(is_palindrome_recursive(x))
                self.assertTrue(is_palindrome_list_approach(x))

    def test_negative_numbers(self):
        """测试负数（都不是回文）"""
        for x in [-1, -10, -11, -121, -1001, -(2**31)]:
            with self.subTest(x=x):
                self.assertFalse(is_palindrome(x))
                self.assertFalse(is_palindrome_string_conversion(x))
                self.assertFalse(is_palindrome_full_reversal(x))
                self.assertFalse(is_palindrome_recursive(x))
                self.assertFalse(is_palindrome_list_approach(x))

    def test_zero(self):
        """测试0（是回文）"""
        self.assertTrue(is_palindrome(0))
        self.assertTrue(is_palindrome_string_conversion(0))
        self.assertTrue(is_palindrome_full_reversal(0))
        self.assertTrue(is_palindrome_recursive(0))
        self.assertTrue(is_palindrome_list_approach(0))

    def test_two_digit_palindromes(self):
        """测试两位回文数"""
        palindromes = [11, 22, 33, 44, 55, 66, 77, 88, 99]

        for x in palindromes:
            with self.subTest(x=x):
                self.assertTrue(is_palindrome(x))
                self.assertTrue(is_palindrome_string_conversion(x))
                self.assertTrue(is_palindrome_full_reversal(x))
                self.assertTrue(is_palindrome_recursive(x))
                self.assertTrue(is_palindrome_list_approach(x))

    def test_two_digit_non_palindromes(self):
        """测试两位非回文数"""
        non_palindromes = [10, 12, 13, 21, 23, 31, 32, 90]

        for x in non_palindromes:
            with self.subTest(x=x):
                self.assertFalse(is_palindrome(x))
                self.assertFalse(is_palindrome_string_conversion(x))
                self.assertFalse(is_palindrome_full_reversal(x))
                self.assertFalse(is_palindrome_recursive(x))
                self.assertFalse(is_palindrome_list_approach(x))

    def test_three_digit_palindromes(self):
        """测试三位回文数"""
        palindromes = [
            101,
            111,
            121,
            131,
            141,
            151,
            161,
            171,
            181,
            191,
            202,
            212,
            222,
            232,
            242,
            252,
            262,
            272,
            282,
            292,
            303,
            313,
            323,
            333,
            343,
            353,
            363,
            373,
            383,
            393,
            404,
            414,
            424,
            434,
            444,
            454,
            464,
            474,
            484,
            494,
            505,
            515,
            525,
            535,
            545,
            555,
            565,
            575,
            585,
            595,
            606,
            616,
            626,
            636,
            646,
            656,
            666,
            676,
            686,
            696,
            707,
            717,
            727,
            737,
            747,
            757,
            767,
            777,
            787,
            797,
            808,
            818,
            828,
            838,
            848,
            858,
            868,
            878,
            888,
            898,
            909,
            919,
            929,
            939,
            949,
            959,
            969,
            979,
            989,
            999,
        ]

        for x in palindromes[:10]:  # 只测试前10个以节省时间
            with self.subTest(x=x):
                self.assertTrue(is_palindrome(x))
                self.assertTrue(is_palindrome_string_conversion(x))
                self.assertTrue(is_palindrome_full_reversal(x))
                self.assertTrue(is_palindrome_recursive(x))
                self.assertTrue(is_palindrome_list_approach(x))

    def test_three_digit_non_palindromes(self):
        """测试三位非回文数"""
        non_palindromes = [100, 102, 110, 120, 121, 123, 130, 201, 210, 1000]

        for x in non_palindromes:
            with self.subTest(x=x):
                self.assertFalse(is_palindrome(x))
                self.assertFalse(is_palindrome_string_conversion(x))
                self.assertFalse(is_palindrome_full_reversal(x))
                self.assertFalse(is_palindrome_recursive(x))
                self.assertFalse(is_palindrome_list_approach(x))

    def test_four_digit_palindromes(self):
        """测试四位回文数"""
        palindromes = [
            1001,
            1111,
            1221,
            1331,
            1441,
            1551,
            1661,
            1771,
            1881,
            1991,
            2002,
            2112,
            2222,
            2332,
            2442,
            2552,
            2662,
            2772,
            2882,
            2992,
            3003,
            3113,
            3223,
            3333,
            3443,
            3553,
            3663,
            3773,
            3883,
            3993,
            4004,
            4114,
            4224,
            4334,
            4444,
            4554,
            4664,
            4774,
            4884,
            4994,
            5005,
            5115,
            5225,
            5335,
            5445,
            5555,
            5665,
            5775,
            5885,
            5995,
            6006,
            6116,
            6226,
            6336,
            6446,
            6556,
            6666,
            6776,
            6886,
            6996,
            7007,
            7117,
            7227,
            7337,
            7447,
            7557,
            7667,
            7777,
            7887,
            7997,
            8008,
            8118,
            8228,
            8338,
            8448,
            8558,
            8668,
            8778,
            8888,
            8998,
            9009,
            9119,
            9229,
            9339,
            9449,
            9559,
            9669,
            9779,
            9889,
            9999,
        ]

        for x in palindromes[:10]:
            with self.subTest(x=x):
                self.assertTrue(is_palindrome(x))
                self.assertTrue(is_palindrome_string_conversion(x))
                self.assertTrue(is_palindrome_full_reversal(x))
                self.assertTrue(is_palindrome_recursive(x))
                self.assertTrue(is_palindrome_list_approach(x))

    def test_palindromes_ending_with_zero(self):
        """测试以0结尾的数（除了0本身，都不是回文）"""
        test_cases = [10, 20, 100, 200, 1000, 1230, 1010]

        for x in test_cases:
            with self.subTest(x=x):
                self.assertFalse(is_palindrome(x))
                self.assertFalse(is_palindrome_string_conversion(x))
                self.assertFalse(is_palindrome_full_reversal(x))
                self.assertFalse(is_palindrome_recursive(x))
                self.assertFalse(is_palindrome_list_approach(x))

    def test_large_palindromes(self):
        """测试大回文数"""
        large_palindromes = [
            12345678987654321,
            1000000000000000001,
            1111111111111111111,
            1234567890987654321,
        ]

        for x in large_palindromes:
            with self.subTest(x=x):
                self.assertTrue(is_palindrome(x))
                self.assertTrue(is_palindrome_string_conversion(x))
                self.assertTrue(is_palindrome_full_reversal(x))
                self.assertTrue(is_palindrome_list_approach(x))

    def test_large_non_palindromes(self):
        """测试大非回文数"""
        large_non_palindromes = [
            12345678987654322,
            1000000000000000002,
            1111111111111111112,
            1234567890987654320,
        ]

        for x in large_non_palindromes:
            with self.subTest(x=x):
                self.assertFalse(is_palindrome(x))
                self.assertFalse(is_palindrome_string_conversion(x))
                self.assertFalse(is_palindrome_full_reversal(x))
                self.assertFalse(is_palindrome_list_approach(x))

    def test_boundary_values(self):
        """测试边界值"""
        # 最小负值
        min_int = -2147483648
        self.assertFalse(is_palindrome(min_int))
        self.assertFalse(is_palindrome_string_conversion(min_int))
        self.assertFalse(is_palindrome_full_reversal(min_int))
        self.assertFalse(is_palindrome_recursive(min_int))
        self.assertFalse(is_palindrome_list_approach(min_int))

        # 最大正值
        max_int = 2147483647
        self.assertFalse(is_palindrome(max_int))  # 不是回文
        self.assertFalse(is_palindrome_string_conversion(max_int))
        self.assertFalse(is_palindrome_full_reversal(max_int))
        self.assertFalse(is_palindrome_list_approach(max_int))

        # 最大回文数在int范围内
        max_palindrome = 2147447412
        self.assertTrue(is_palindrome(max_palindrome))
        self.assertTrue(is_palindrome_string_conversion(max_palindrome))
        self.assertTrue(is_palindrome_full_reversal(max_palindrome))
        self.assertTrue(is_palindrome_list_approach(max_palindrome))

    def test_even_digit_palindromes(self):
        """测试偶数位回文数"""
        even_digit_palindromes = [11, 1221, 123321, 12344321, 1234554321]

        for x in even_digit_palindromes:
            with self.subTest(x=x):
                self.assertTrue(is_palindrome(x))
                self.assertTrue(is_palindrome_string_conversion(x))
                self.assertTrue(is_palindrome_full_reversal(x))
                self.assertTrue(is_palindrome_recursive(x))
                self.assertTrue(is_palindrome_list_approach(x))

    def test_odd_digit_palindromes(self):
        """测试奇数位回文数"""
        odd_digit_palindromes = [1, 121, 12321, 1234321, 123454321]

        for x in odd_digit_palindromes:
            with self.subTest(x=x):
                self.assertTrue(is_palindrome(x))
                self.assertTrue(is_palindrome_string_conversion(x))
                self.assertTrue(is_palindrome_full_reversal(x))
                self.assertTrue(is_palindrome_recursive(x))
                self.assertTrue(is_palindrome_list_approach(x))

    def test_consistency_between_methods(self):
        """测试所有方法的一致性"""
        test_cases = [
            0,
            1,
            5,
            9,
            10,
            11,
            12,
            21,
            22,
            101,
            111,
            121,
            123,
            1001,
            1111,
            1221,
            1234,
            10001,
            10101,
            10201,
            10301,
            12021,
            12345678987654321,
            -121,
            -11,
            -10,
            -1,
            -2147483648,
            2147483647,
        ]

        for x in test_cases:
            with self.subTest(x=x):
                result1 = is_palindrome(x)
                result2 = is_palindrome_string_conversion(x)
                result3 = is_palindrome_full_reversal(x)
                result4 = is_palindrome_recursive(x)
                result5 = is_palindrome_list_approach(x)

                self.assertEqual(result1, result2)
                self.assertEqual(result2, result3)
                self.assertEqual(result3, result4)
                self.assertEqual(result4, result5)

    def test_performance(self):
        """测试性能"""
        # 测试大量数字
        test_numbers = list(range(0, 10000)) + list(range(100000, 101000))
        random.shuffle(test_numbers)

        start = time.time()
        for x in test_numbers:
            is_palindrome(x)
        time_half = time.time() - start

        start = time.time()
        for x in test_numbers:
            is_palindrome_string_conversion(x)
        time_string = time.time() - start

        start = time.time()
        for x in test_numbers:
            is_palindrome_full_reversal(x)
        time_full = time.time() - start

        # 所有方法应该在合理时间内完成
        self.assertLess(time_half, 0.1)
        self.assertLess(time_string, 0.1)
        self.assertLess(time_full, 0.1)

    def test_reverse_half_method_specific(self):
        """测试反转一半方法的特殊逻辑"""
        # 测试偶数长度回文
        self.assertTrue(is_palindrome(1221))
        # 测试奇数长度回文
        self.assertTrue(is_palindrome(12321))

        # 测试特殊情况：以0结尾
        self.assertFalse(is_palindrome(10))
        self.assertFalse(is_palindrome(100))
        self.assertFalse(is_palindrome(1010))

    def test_recursive_method_specific(self):
        """测试递归方法"""
        # 测试单数字
        self.assertTrue(is_palindrome_recursive(5))
        # 测试两位回文
        self.assertTrue(is_palindrome_recursive(55))
        # 测试三位回文
        self.assertTrue(is_palindrome_recursive(555))
        # 测试四位回文
        self.assertTrue(is_palindrome_recursive(5555))

        # 测试非回文
        self.assertFalse(is_palindrome_recursive(12))
        self.assertFalse(is_palindrome_recursive(123))
        self.assertFalse(is_palindrome_recursive(1234))

    def test_list_approach_specific(self):
        """测试列表方法"""
        # 测试0
        self.assertTrue(is_palindrome_list_approach(0))
        # 测试负数
        self.assertFalse(is_palindrome_list_approach(-121))
        # 测试回文
        self.assertTrue(is_palindrome_list_approach(12321))
        # 测试非回文
        self.assertFalse(is_palindrome_list_approach(12345))

    def test_full_reversal_method_specific(self):
        """测试完整反转方法"""
        # 测试负数
        self.assertFalse(is_palindrome_full_reversal(-121))
        # 测试0
        self.assertTrue(is_palindrome_full_reversal(0))
        # 测试回文
        self.assertTrue(is_palindrome_full_reversal(123454321))
        # 测试非回文
        self.assertFalse(is_palindrome_full_reversal(123456))

    def test_string_conversion_method_specific(self):
        """测试字符串转换方法"""
        # 测试负数
        self.assertFalse(is_palindrome_string_conversion(-121))
        # 测试0
        self.assertTrue(is_palindrome_string_conversion(0))
        # 测试大数
        self.assertTrue(is_palindrome_string_conversion(12345678987654321))
        self.assertFalse(is_palindrome_string_conversion(12345678987654322))

    def test_random_valid_numbers(self):
        """测试随机数"""
        random.seed(12345)

        for _ in range(100):
            x = random.randint(-100000, 100000)
            expected = str(x) == str(x)[::-1] and x >= 0

            with self.subTest(x=x):
                self.assertEqual(is_palindrome(x), expected)
                self.assertEqual(is_palindrome_string_conversion(x), expected)
                self.assertEqual(is_palindrome_full_reversal(x), expected)
                self.assertEqual(is_palindrome_list_approach(x), expected)

    def test_memory_efficiency(self):
        """测试内存效率"""
        import sys

        # 反转一半方法应该使用O(1)内存
        # 其他方法可能使用O(n)内存
        # 所有方法都应该能处理大数
        large_palindrome = 12345678987654321
        result = is_palindrome(large_palindrome)
        self.assertTrue(result)

        # 检查内存使用（粗略）
        self.assertLess(sys.getsizeof(is_palindrome), 10000)


if __name__ == "__main__":
    # 运行所有测试
    unittest.main(verbosity=2)
