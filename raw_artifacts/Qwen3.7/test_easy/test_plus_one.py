import unittest
from typing import List


def plus_one(digits: List[int]) -> List[int]:
    """从右往左遍历法"""
    for i in range(len(digits) - 1, -1, -1):
        if digits[i] < 9:
            digits[i] += 1
            return digits
        digits[i] = 0
    return [1] + digits


def plus_one_alternative(digits: List[int]) -> List[int]:
    """进位法"""
    carry = 1
    result = digits[:]
    
    for i in range(len(result) - 1, -1, -1):
        total = result[i] + carry
        result[i] = total % 10
        carry = total // 10
        
        if carry == 0:
            break
    
    if carry > 0:
        return [carry] + result
    
    return result


def plus_one_string_conversion(digits: List[int]) -> List[int]:
    """字符串转换法"""
    num = int(''.join(map(str, digits)))
    num += 1
    return [int(d) for d in str(num)]


class TestPlusOne(unittest.TestCase):
    
    def setUp(self):
        """定义测试用例：(输入, 期望输出)"""
        self.test_cases = [
            # (输入, 期望输出)
            ([1, 2, 3], [1, 2, 4]),           # 题目示例1：普通情况，末位非9
            ([4, 3, 2, 1], [4, 3, 2, 2]),     # 题目示例2：普通情况
            ([9], [1, 0]),                     # 题目示例3：单个9，需要进位
            ([9, 9], [1, 0, 0]),               # 全是9，两位
            ([9, 9, 9], [1, 0, 0, 0]),         # 全是9，三位
            ([0], [1]),                        # 单个0
            ([1, 0, 9], [1, 1, 0]),            # 中间有0，末位是9
            ([1, 9, 9], [2, 0, 0]),            # 连续进位
            ([2, 9, 9, 9], [3, 0, 0, 0]),      # 多位连续进位
            ([1, 2, 3, 4, 5], [1, 2, 3, 4, 6]), # 较长数组，末位非9
            ([1, 0, 0, 0], [1, 0, 0, 1]),      # 中间多个0
            ([9, 8, 7, 6, 5, 4, 3, 2, 1, 0], [9, 8, 7, 6, 5, 4, 3, 2, 1, 1]), # 长数组
        ]
    
    def _run_test_for_method(self, method):
        """辅助方法：对指定函数运行所有测试用例"""
        for digits, expected in self.test_cases:
            # 创建副本，因为 plus_one 会原地修改输入
            digits_copy = digits.copy() if method == plus_one else digits
            with self.subTest(method=method.__name__, digits=digits):
                result = method(digits_copy)
                self.assertEqual(
                    result, expected,
                    f"输入 {digits}，期望 {expected}，实际得到 {result}"
                )
    
    def test_plus_one(self):
        """测试 plus_one（从右往左遍历法）"""
        self._run_test_for_method(plus_one)
    
    def test_plus_one_alternative(self):
        """测试 plus_one_alternative（进位法）"""
        self._run_test_for_method(plus_one_alternative)
    
    def test_plus_one_string_conversion(self):
        """测试 plus_one_string_conversion（字符串转换法）"""
        self._run_test_for_method(plus_one_string_conversion)
    
    def test_all_methods_consistency(self):
        """验证三种方法对所有用例的输出结果完全一致"""
        for digits, expected in self.test_cases:
            with self.subTest(digits=digits):
                result1 = plus_one(digits.copy())
                result2 = plus_one_alternative(digits)
                result3 = plus_one_string_conversion(digits)
                self.assertEqual(result1, result2)
                self.assertEqual(result2, result3)
                self.assertEqual(result1, expected)
    
    def test_edge_cases(self):
        """测试边界情况"""
        # 最大长度：100个9
        digits_100_nines = [9] * 100
        expected_100_nines = [1] + [0] * 100
        result1 = plus_one(digits_100_nines.copy())
        result2 = plus_one_alternative([9] * 100)
        result3 = plus_one_string_conversion([9] * 100)
        self.assertEqual(result1, expected_100_nines)
        self.assertEqual(result2, expected_100_nines)
        self.assertEqual(result3, expected_100_nines)
        self.assertEqual(len(result1), 101)  # 进位后长度+1
        
        # 最大长度：100位非9数字
        digits_100_normal = [1] * 100
        expected_100_normal = [1] * 99 + [2]
        self.assertEqual(plus_one(digits_100_normal.copy()), expected_100_normal)


if __name__ == "__main__":
    unittest.main(verbosity=2)