import unittest
from typing import List


def is_palindrome(x: int) -> bool:
    """反转一半数字法（最优解）"""
    if x < 0 or (x % 10 == 0 and x != 0):
        return False
    
    reversed_half = 0
    while x > reversed_half:
        reversed_half = reversed_half * 10 + x % 10
        x //= 10
    return x == reversed_half or x == reversed_half // 10


def is_palindrome_string_conversion(x: int) -> bool:
    """字符串转换法"""
    s = str(x)
    return s == s[::-1]


def is_palindrome_full_reversal(x: int) -> bool:
    """完全反转法"""
    if x < 0:
        return False
    
    original = x
    reversed_num = 0
    while x > 0:
        reversed_num = reversed_num * 10 + x % 10
        x //= 10
    
    return original == reversed_num


def is_palindrome_recursive(x: int) -> bool:
    """递归法"""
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
    """列表法"""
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


class TestIsPalindrome(unittest.TestCase):
    
    def setUp(self):
        """定义测试用例：(输入, 期望输出)"""
        self.test_cases = [
            # (输入, 期望输出)
            (121, True),                    # 题目示例1：普通回文数
            (-121, False),                  # 题目示例2：负数不是回文
            (10, False),                    # 题目示例3：末尾为0的非回文
            (0, True),                      # 边界：单个0是回文
            (1, True),                      # 单位数都是回文
            (7, True),                      # 单位数都是回文
            (11, True),                     # 两位相同数字
            (12, False),                    # 两位不同数字
            (1221, True),                   # 偶数位回文
            (12321, True),                  # 奇数位回文
            (12345, False),                 # 非回文
            (1001, True),                   # 中间有0的回文
            (1000021, True),                # 多位中间有0的回文
            (1000, False),                  # 末尾多个0
            (1234321, True),                # 较长回文
            (2147447412, True),             # 接近int上限的回文
            (-2147483648, False),           # int下限（负数）
            (2147483647, False),            # int上限（非回文）
        ]
    
    def _run_test_for_method(self, method):
        """辅助方法：对指定函数运行所有测试用例"""
        for x, expected in self.test_cases:
            with self.subTest(method=method.__name__, x=x):
                result = method(x)
                self.assertEqual(
                    result, expected,
                    f"输入 {x}，期望 {expected}，实际得到 {result}"
                )
    
    def test_is_palindrome(self):
        """测试 is_palindrome（反转一半数字法）"""
        self._run_test_for_method(is_palindrome)
    
    def test_is_palindrome_string_conversion(self):
        """测试 is_palindrome_string_conversion（字符串转换法）"""
        self._run_test_for_method(is_palindrome_string_conversion)
    
    def test_is_palindrome_full_reversal(self):
        """测试 is_palindrome_full_reversal（完全反转法）"""
        self._run_test_for_method(is_palindrome_full_reversal)
    
    def test_is_palindrome_recursive(self):
        """测试 is_palindrome_recursive（递归法）"""
        self._run_test_for_method(is_palindrome_recursive)
    
    def test_is_palindrome_list_approach(self):
        """测试 is_palindrome_list_approach（列表法）"""
        self._run_test_for_method(is_palindrome_list_approach)
    
    def test_all_methods_consistency(self):
        """验证五种方法对所有用例的输出结果完全一致"""
        for x, expected in self.test_cases:
            with self.subTest(x=x):
                results = [
                    is_palindrome(x),
                    is_palindrome_string_conversion(x),
                    is_palindrome_full_reversal(x),
                    is_palindrome_recursive(x),
                    is_palindrome_list_approach(x),
                ]
                # 所有结果应该相等且等于期望值
                self.assertTrue(
                    all(r == expected for r in results),
                    f"输入 {x}，期望 {expected}，实际结果 {results}"
                )


if __name__ == "__main__":
    unittest.main(verbosity=2)