import unittest
from typing import List


def missing_number(nums: List[int]) -> int:
    n = len(nums)
    expected_sum = n * (n + 1) // 2
    actual_sum = sum(nums)
    return expected_sum - actual_sum


def missing_number_xor(nums: List[int]) -> int:
    result = len(nums)
    for i, num in enumerate(nums):
        result ^= i ^ num
    return result


def missing_number_set(nums: List[int]) -> int:
    n = len(nums)
    expected = set(range(n + 1))
    actual = set(nums)
    return list(expected - actual)[0]


class TestMissingNumber(unittest.TestCase):
    
    def setUp(self):
        """每个测试方法执行前都会调用，定义测试用例"""
        self.test_cases = [
            # (输入, 期望输出)
            ([3, 0, 1], 2),
            ([0, 1], 2),
            ([9, 6, 4, 2, 3, 5, 7, 0, 1], 8),
            ([0], 1),           # 边界：只有一个元素，缺失1
            ([1], 0),           # 边界：只有一个元素，缺失0
            ([0, 2, 3, 4, 5], 1),  # 缺失中间值
            ([1, 2, 3, 4, 5], 0),  # 缺失0
            ([0, 1, 2, 3, 4], 5),  # 缺失最大值n
        ]
    
    def test_missing_number_sum(self):
        """测试求和法"""
        for nums, expected in self.test_cases:
            with self.subTest(nums=nums):
                result = missing_number(nums)
                self.assertEqual(result, expected, 
                    f"输入 {nums}，期望 {expected}，实际得到 {result}")
    
    def test_missing_number_xor(self):
        """测试异或法"""
        for nums, expected in self.test_cases:
            with self.subTest(nums=nums):
                result = missing_number_xor(nums)
                self.assertEqual(result, expected, 
                    f"输入 {nums}，期望 {expected}，实际得到 {result}")
    
    def test_missing_number_set(self):
        """测试集合法"""
        for nums, expected in self.test_cases:
            with self.subTest(nums=nums):
                result = missing_number_set(nums)
                self.assertEqual(result, expected, 
                    f"输入 {nums}，期望 {expected}，实际得到 {result}")
    
    def test_all_methods_consistency(self):
        """测试三种方法的结果是否一致"""
        for nums, expected in self.test_cases:
            with self.subTest(nums=nums):
                result1 = missing_number(nums)
                result2 = missing_number_xor(nums)
                result3 = missing_number_set(nums)
                self.assertEqual(result1, result2, result3, expected)


if __name__ == "__main__":
    # 运行测试，verbosity=2 显示更详细的输出
    unittest.main(verbosity=2)