import unittest
from typing import List, Optional
import random


# 全局变量用于模拟 bad version
_bad_version = None


def is_bad_version(version: int) -> bool:
    """模拟API：判断版本是否坏"""
    return version >= _bad_version


def first_bad_version(n: int) -> int:
    left, right = 1, n

    while left < right:
        mid = left + (right - left) // 2

        if is_bad_version(mid):
            right = mid
        else:
            left = mid + 1

    return left


def first_bad_version_alternative(n: int) -> int:
    left, right = 1, n
    first_bad = n

    while left <= right:
        mid = left + (right - left) // 2

        if is_bad_version(mid):
            first_bad = mid
            right = mid - 1
        else:
            left = mid + 1

    return first_bad


def first_bad_version_linear(n: int) -> int:
    """线性查找（用于测试比较，不是最优解）"""
    for i in range(1, n + 1):
        if is_bad_version(i):
            return i
    return n


class TestFirstBadVersion(unittest.TestCase):
    """测试第一个坏版本问题"""

    def setUp(self):
        """每个测试前重置全局变量"""
        global _bad_version
        _bad_version = None

    def test_given_examples(self):
        """测试题目给出的示例"""
        global _bad_version

        # Example 1: n = 5, bad = 4
        _bad_version = 4
        self.assertEqual(first_bad_version(5), 4)
        self.assertEqual(first_bad_version_alternative(5), 4)

        # Example 2: n = 1, bad = 1
        _bad_version = 1
        self.assertEqual(first_bad_version(1), 1)
        self.assertEqual(first_bad_version_alternative(1), 1)

    def test_bad_at_beginning(self):
        """测试坏版本在开头"""
        global _bad_version
        test_cases = [1, 2, 3, 5, 10]

        for n in test_cases:
            with self.subTest(n=n):
                _bad_version = 1
                self.assertEqual(first_bad_version(n), 1)
                self.assertEqual(first_bad_version_alternative(n), 1)
                self.assertEqual(first_bad_version_linear(n), 1)

    def test_bad_at_end(self):
        """测试坏版本在结尾"""
        global _bad_version
        test_cases = [1, 2, 3, 5, 10, 20]

        for n in test_cases:
            with self.subTest(n=n):
                _bad_version = n
                self.assertEqual(first_bad_version(n), n)
                self.assertEqual(first_bad_version_alternative(n), n)
                self.assertEqual(first_bad_version_linear(n), n)

    def test_middle_bad(self):
        """测试坏版本在中间"""
        global _bad_version
        test_cases = [(5, 3), (10, 5), (10, 7), (20, 12), (100, 50)]

        for n, bad in test_cases:
            with self.subTest(n=n, bad=bad):
                _bad_version = bad
                self.assertEqual(first_bad_version(n), bad)
                self.assertEqual(first_bad_version_alternative(n), bad)
                self.assertEqual(first_bad_version_linear(n), bad)

    def test_all_bad_scenarios(self):
        """测试各种坏版本位置"""
        global _bad_version

        for n in range(1, 20):
            for bad in range(1, n + 1):
                with self.subTest(n=n, bad=bad):
                    _bad_version = bad
                    self.assertEqual(first_bad_version(n), bad)
                    self.assertEqual(first_bad_version_alternative(n), bad)
                    self.assertEqual(first_bad_version_linear(n), bad)

    def test_random_scenarios(self):
        """测试随机场景"""
        global _bad_version
        random.seed(42)

        for _ in range(20):
            n = random.randint(1, 1000)
            bad = random.randint(1, n)

            with self.subTest(n=n, bad=bad):
                _bad_version = bad
                self.assertEqual(first_bad_version(n), bad)
                self.assertEqual(first_bad_version_alternative(n), bad)

    def test_api_call_count(self):
        """测试API调用次数（二分查找应该O(log n)）"""
        global _bad_version

        # 创建一个可计数的包装函数
        class ApiCounter:
            def __init__(self):
                self.count = 0
                self.is_bad_version = self._is_bad_version

            def _is_bad_version(self, version):
                self.count += 1
                return version >= _bad_version

        for n in [10, 100, 1000, 10000]:
            with self.subTest(n=n):
                _bad_version = n // 2
                counter = ApiCounter()

                # 替换全局函数
                global is_bad_version
                original_is_bad_version = is_bad_version
                is_bad_version = counter._is_bad_version

                try:
                    first_bad_version(n)
                    # 二分查找的调用次数应该是 O(log n)
                    max_calls = n.bit_length() + 1
                    self.assertLessEqual(counter.count, max_calls)
                finally:
                    is_bad_version = original_is_bad_version

    def test_edge_cases(self):
        """测试边缘情况"""
        global _bad_version

        # n = 1
        _bad_version = 1
        self.assertEqual(first_bad_version(1), 1)
        self.assertEqual(first_bad_version_alternative(1), 1)

        # n = 2, bad = 1
        _bad_version = 1
        self.assertEqual(first_bad_version(2), 1)
        self.assertEqual(first_bad_version_alternative(2), 1)

        # n = 2, bad = 2
        _bad_version = 2
        self.assertEqual(first_bad_version(2), 2)
        self.assertEqual(first_bad_version_alternative(2), 2)

    def test_large_values(self):
        """测试大数值"""
        global _bad_version

        large_n = 10**9  # 1 billion
        bad = large_n // 2

        _bad_version = bad
        self.assertEqual(first_bad_version(large_n), bad)
        self.assertEqual(first_bad_version_alternative(large_n), bad)

    def test_bad_version_one(self):
        """测试坏版本为1的各种n"""
        global _bad_version

        for n in [1, 2, 5, 10, 50, 100]:
            with self.subTest(n=n):
                _bad_version = 1
                self.assertEqual(first_bad_version(n), 1)
                self.assertEqual(first_bad_version_alternative(n), 1)

    def test_bad_version_n(self):
        """测试坏版本为n的各种n"""
        global _bad_version

        for n in [1, 2, 5, 10, 50, 100]:
            with self.subTest(n=n):
                _bad_version = n
                self.assertEqual(first_bad_version(n), n)
                self.assertEqual(first_bad_version_alternative(n), n)

    def test_all_versions_good_should_not_happen(self):
        """测试所有版本都好的情况（虽然题目保证至少有一个坏版本）"""
        # 此测试验证如果所有版本都好，算法会返回最后一个版本
        # 在实际使用中不会发生，但测试算法的健壮性
        global _bad_version
        n = 10
        _bad_version = n + 1  # 让所有版本都好
        self.assertEqual(first_bad_version(n), n)
        self.assertEqual(first_bad_version_alternative(n), n)

    def test_consistency_between_methods(self):
        """测试所有方法的一致性"""
        global _bad_version

        for n in [1, 2, 5, 10, 50, 100]:
            for bad in range(1, n + 1):
                with self.subTest(n=n, bad=bad):
                    _bad_version = bad
                    result1 = first_bad_version(n)
                    result2 = first_bad_version_alternative(n)
                    result3 = first_bad_version_linear(n)

                    self.assertEqual(result1, result2)
                    self.assertEqual(result2, result3)
                    self.assertEqual(result3, bad)

    def test_no_overflow(self):
        """测试没有整数溢出（使用mid = left + (right - left) // 2）"""
        global _bad_version

        n = 2**31 - 1  # 最大int
        bad = n // 2

        _bad_version = bad
        # 应该不会溢出
        self.assertEqual(first_bad_version(n), bad)
        self.assertEqual(first_bad_version_alternative(n), bad)

    def test_performance_optimization(self):
        """测试性能优化：二分查找 vs 线性查找"""
        global _bad_version

        import time

        n = 100000
        bad = n // 2
        _bad_version = bad

        # 测试二分查找
        start = time.time()
        first_bad_version(n)
        binary_time = time.time() - start

        # 测试线性查找
        start = time.time()
        first_bad_version_linear(n)
        linear_time = time.time() - start

        # 二分查找应该快得多
        self.assertLess(binary_time, linear_time / 10)


class TestBadVersionAPI(unittest.TestCase):
    """测试API模拟"""

    def test_is_bad_version_api(self):
        """测试is_bad_version函数"""
        global _bad_version

        _bad_version = 5

        self.assertFalse(is_bad_version(1))
        self.assertFalse(is_bad_version(2))
        self.assertFalse(is_bad_version(3))
        self.assertFalse(is_bad_version(4))
        self.assertTrue(is_bad_version(5))
        self.assertTrue(is_bad_version(6))
        self.assertTrue(is_bad_version(10))

        _bad_version = 1
        self.assertTrue(is_bad_version(1))
        self.assertTrue(is_bad_version(2))
        self.assertTrue(is_bad_version(3))


if __name__ == "__main__":
    # 运行所有测试
    unittest.main(verbosity=2)
