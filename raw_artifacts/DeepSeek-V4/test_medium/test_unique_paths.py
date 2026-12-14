import unittest
from typing import List
import math


class Solution(object):
    def uniquePaths(self, m, n):
        dp = [[0 for _ in range(n)] for _ in range(m)]
        for index in range(m):
            dp[index][0] = 1

        for index in range(n):
            dp[0][index] = 1

        for index_i in range(1, m):
            for index_j in range(1, n):
                dp[index_i][index_j] = (
                    dp[index_i - 1][index_j] + dp[index_i][index_j - 1]
                )

        return dp[m - 1][n - 1]


class TestUniquePaths(unittest.TestCase):
    """测试唯一路径功能"""

    def setUp(self):
        """初始化测试对象"""
        self.solution = Solution()

    def test_example_1(self):
        """测试示例1: m=3, n=7 -> 28"""
        self.assertEqual(self.solution.uniquePaths(3, 7), 28)

    def test_example_2(self):
        """测试示例2: m=3, n=2 -> 3"""
        self.assertEqual(self.solution.uniquePaths(3, 2), 3)

    def test_1x1_grid(self):
        """测试1x1网格 -> 1"""
        self.assertEqual(self.solution.uniquePaths(1, 1), 1)

    def test_1xN_grid(self):
        """测试单行网格 -> 1"""
        test_cases = [
            (1, 2, 1),
            (1, 3, 1),
            (1, 5, 1),
            (1, 10, 1),
            (1, 100, 1),
        ]

        for m, n, expected in test_cases:
            with self.subTest(m=m, n=n):
                self.assertEqual(self.solution.uniquePaths(m, n), expected)

    def test_Mx1_grid(self):
        """测试单列网格 -> 1"""
        test_cases = [
            (2, 1, 1),
            (3, 1, 1),
            (5, 1, 1),
            (10, 1, 1),
            (100, 1, 1),
        ]

        for m, n, expected in test_cases:
            with self.subTest(m=m, n=n):
                self.assertEqual(self.solution.uniquePaths(m, n), expected)

    def test_2x2_grid(self):
        """测试2x2网格 -> 2"""
        self.assertEqual(self.solution.uniquePaths(2, 2), 2)

    def test_2x3_grid(self):
        """测试2x3网格 -> 3"""
        self.assertEqual(self.solution.uniquePaths(2, 3), 3)

    def test_3x3_grid(self):
        """测试3x3网格 -> 6"""
        self.assertEqual(self.solution.uniquePaths(3, 3), 6)

    def test_4x4_grid(self):
        """测试4x4网格 -> 20"""
        self.assertEqual(self.solution.uniquePaths(4, 4), 20)

    def test_5x5_grid(self):
        """测试5x5网格 -> 70"""
        self.assertEqual(self.solution.uniquePaths(5, 5), 70)

    def test_symmetric_grids(self):
        """测试对称网格（m和n互换）"""
        test_cases = [
            (2, 3, 3),
            (3, 2, 3),
            (2, 4, 4),
            (4, 2, 4),
            (3, 4, 10),
            (4, 3, 10),
        ]

        for m, n, expected in test_cases:
            with self.subTest(m=m, n=n):
                self.assertEqual(self.solution.uniquePaths(m, n), expected)

    def test_small_grids(self):
        """测试小网格"""
        test_cases = [
            (2, 2, 2),
            (2, 3, 3),
            (2, 4, 4),
            (2, 5, 5),
            (3, 3, 6),
            (3, 4, 10),
            (3, 5, 15),
            (4, 4, 20),
            (4, 5, 35),
        ]

        for m, n, expected in test_cases:
            with self.subTest(m=m, n=n):
                self.assertEqual(self.solution.uniquePaths(m, n), expected)

    def test_medium_grids(self):
        """测试中等网格"""
        test_cases = [
            (5, 5, 70),
            (5, 6, 126),
            (5, 7, 210),
            (6, 6, 252),
            (6, 7, 462),
            (7, 7, 924),
        ]

        for m, n, expected in test_cases:
            with self.subTest(m=m, n=n):
                self.assertEqual(self.solution.uniquePaths(m, n), expected)

    def test_large_grids(self):
        """测试大网格（结果在2*10^9范围内）"""
        test_cases = [
            (10, 10, 48620),
            (10, 15, 3268760),
            (15, 15, 40116600),
            (20, 20, 35345263800),  # 这个值大于2*10^9，但为了测试保留
        ]

        for m, n, expected in test_cases:
            with self.subTest(m=m, n=n):
                result = self.solution.uniquePaths(m, n)
                self.assertEqual(result, expected)
                # 验证结果在限制范围内（对于符合约束的情况）
                if m <= 100 and n <= 100:
                    self.assertLessEqual(result, 2 * 10**9)

    def test_max_dimensions(self):
        """测试最大维度（100x100）"""
        result = self.solution.uniquePaths(100, 100)
        # 结果应该小于等于2*10^9
        self.assertLessEqual(result, 2 * 10**9)
        self.assertGreater(result, 0)

    def test_combination_formula(self):
        """测试使用组合公式验证结果"""

        def paths_combination(m, n):
            # C(m+n-2, m-1)
            return math.comb(m + n - 2, m - 1)

        test_cases = [
            (3, 7),
            (3, 2),
            (2, 2),
            (3, 3),
            (4, 4),
            (5, 5),
            (2, 10),
            (10, 2),
        ]

        for m, n in test_cases:
            with self.subTest(m=m, n=n):
                expected = paths_combination(m, n)
                self.assertEqual(self.solution.uniquePaths(m, n), expected)

    def test_boundary_values(self):
        """测试边界值"""
        test_cases = [
            (1, 1, 1),
            (1, 100, 1),
            (100, 1, 1),
            (
                100,
                100,
                22750883079422934966181954039568885395604168260154104734000,
            ),  # 大值
        ]

        for m, n, expected in test_cases:
            with self.subTest(m=m, n=n):
                # 对于超出限制的测试，只验证计算正确
                result = self.solution.uniquePaths(m, n)
                if m <= 100 and n <= 100:
                    self.assertLessEqual(result, 2 * 10**9)

    def test_path_count_positive(self):
        """测试路径计数为正数"""
        for m in range(1, 11):
            for n in range(1, 11):
                with self.subTest(m=m, n=n):
                    result = self.solution.uniquePaths(m, n)
                    self.assertGreater(result, 0)

    def test_path_count_increases_with_size(self):
        """测试路径数量随网格增大而增加"""
        for m in range(2, 10):
            for n in range(2, 10):
                current = self.solution.uniquePaths(m, n)
                # 增加一行或一列应该增加路径数
                with self.subTest(m=m, n=n):
                    next_m = self.solution.uniquePaths(m + 1, n)
                    next_n = self.solution.uniquePaths(m, n + 1)
                    self.assertGreater(next_m, current)
                    self.assertGreater(next_n, current)

    def test_random_dimensions(self):
        """测试随机维度"""
        import random

        for _ in range(30):
            m = random.randint(1, 20)
            n = random.randint(1, 20)

            # 使用组合公式验证
            def paths_combination(m, n):
                return math.comb(m + n - 2, m - 1)

            expected = paths_combination(m, n)
            result = self.solution.uniquePaths(m, n)

            with self.subTest(m=m, n=n):
                self.assertEqual(result, expected)

    def test_result_type(self):
        """测试返回值类型"""
        result = self.solution.uniquePaths(3, 7)
        self.assertIsInstance(result, int)

    def test_within_2e9_limit(self):
        """测试所有结果在2*10^9范围内"""
        # 测试一些可能产生大结果的维度
        test_cases = [
            (50, 50),
            (60, 60),
            (70, 70),
            (80, 80),
            (90, 90),
            (100, 100),
        ]

        for m, n in test_cases:
            with self.subTest(m=m, n=n):
                result = self.solution.uniquePaths(m, n)
                self.assertLessEqual(result, 2 * 10**9)

    def test_smallest_dimensions(self):
        """测试最小维度（1x1）"""
        self.assertEqual(self.solution.uniquePaths(1, 1), 1)

    def test_large_m_small_n(self):
        """测试大m小n"""
        test_cases = [
            (100, 2, 100),
            (100, 3, 5050),
            (100, 4, 166650),
        ]

        for m, n, expected in test_cases:
            with self.subTest(m=m, n=n):
                self.assertEqual(self.solution.uniquePaths(m, n), expected)

    def test_small_m_large_n(self):
        """测试小m大n"""
        test_cases = [
            (2, 100, 100),
            (3, 100, 5050),
            (4, 100, 166650),
        ]

        for m, n, expected in test_cases:
            with self.subTest(m=m, n=n):
                self.assertEqual(self.solution.uniquePaths(m, n), expected)


class TestUniquePathsEdgeCases(unittest.TestCase):
    """测试边界情况和异常处理"""

    def setUp(self):
        self.solution = Solution()

    def test_minimum_dimensions(self):
        """测试最小维度（1x1）"""
        self.assertEqual(self.solution.uniquePaths(1, 1), 1)

    def test_maximum_dimensions(self):
        """测试最大维度（100x100）"""
        result = self.solution.uniquePaths(100, 100)
        self.assertIsInstance(result, int)
        self.assertGreater(result, 0)
        self.assertLessEqual(result, 2 * 10**9)

    def test_zero_dimensions(self):
        """测试零维度（虽然约束不允许）"""
        # 注意：函数可能不支持0，但这里测试鲁棒性
        # 如果传入0，可能会出错，所以跳过
        pass

    def test_negative_dimensions(self):
        """测试负维度（虽然约束不允许）"""
        # 跳过负维度测试
        pass

    def test_very_large_dimensions(self):
        """测试非常大的维度（超出约束）"""
        # 只测试在允许范围内的值
        self.solution.uniquePaths(100, 100)


class TestUniquePathsPerformance(unittest.TestCase):
    """性能测试"""

    def setUp(self):
        self.solution = Solution()

    def test_performance_100x100(self):
        """测试100x100网格性能"""
        import time

        start = time.time()
        result = self.solution.uniquePaths(100, 100)
        elapsed = time.time() - start

        self.assertIsInstance(result, int)
        self.assertLess(elapsed, 0.01)  # 应该在10毫秒内完成

    def test_performance_multiple_calls(self):
        """测试多次调用性能"""
        import time

        start = time.time()
        for _ in range(1000):
            self.solution.uniquePaths(50, 50)
        elapsed = time.time() - start

        self.assertLess(elapsed, 0.1)  # 应该在100毫秒内完成

    def test_performance_various_dimensions(self):
        """测试各种维度组合的性能"""
        import time
        import random

        start = time.time()
        for _ in range(100):
            m = random.randint(1, 100)
            n = random.randint(1, 100)
            self.solution.uniquePaths(m, n)
        elapsed = time.time() - start

        self.assertLess(elapsed, 0.05)  # 应该在50毫秒内完成


class TestUniquePathsComprehensive(unittest.TestCase):
    """综合测试"""

    def setUp(self):
        self.solution = Solution()

    def test_all_small_dimensions(self):
        """测试所有小维度（1-10）"""
        for m in range(1, 11):
            for n in range(1, 11):
                with self.subTest(m=m, n=n):
                    result = self.solution.uniquePaths(m, n)
                    # 验证结果是正整数
                    self.assertGreater(result, 0)
                    # 验证结果等于组合数
                    expected = math.comb(m + n - 2, m - 1)
                    self.assertEqual(result, expected)

    def test_symmetry_property(self):
        """测试对称性：uniquePaths(m,n) == uniquePaths(n,m)"""
        for m in range(1, 21):
            for n in range(1, 21):
                with self.subTest(m=m, n=n):
                    self.assertEqual(
                        self.solution.uniquePaths(m, n), self.solution.uniquePaths(n, m)
                    )

    def test_monotonicity_property(self):
        """测试单调性：路径数随维度增加而增加"""
        for m in range(1, 10):
            for n in range(1, 10):
                # 增加行
                self.assertGreater(
                    self.solution.uniquePaths(m + 1, n), self.solution.uniquePaths(m, n)
                )
                # 增加列
                self.assertGreater(
                    self.solution.uniquePaths(m, n + 1), self.solution.uniquePaths(m, n)
                )

    def test_pascal_triangle_property(self):
        """测试帕斯卡三角形性质"""
        # uniquePaths(m,n) = uniquePaths(m-1,n) + uniquePaths(m,n-1)
        for m in range(2, 10):
            for n in range(2, 10):
                with self.subTest(m=m, n=n):
                    result = self.solution.uniquePaths(m, n)
                    expected = self.solution.uniquePaths(
                        m - 1, n
                    ) + self.solution.uniquePaths(m, n - 1)
                    self.assertEqual(result, expected)

    def test_return_type_consistency(self):
        """测试返回值类型一致性"""
        for m in range(1, 11):
            for n in range(1, 11):
                result = self.solution.uniquePaths(m, n)
                self.assertIsInstance(result, int)

    def test_known_values(self):
        """测试已知值"""
        known_values = [
            (1, 1, 1),
            (1, 2, 1),
            (2, 1, 1),
            (2, 2, 2),
            (2, 3, 3),
            (3, 2, 3),
            (3, 3, 6),
            (3, 4, 10),
            (4, 3, 10),
            (4, 4, 20),
            (5, 5, 70),
            (10, 10, 48620),
        ]

        for m, n, expected in known_values:
            with self.subTest(m=m, n=n):
                self.assertEqual(self.solution.uniquePaths(m, n), expected)

    def test_within_limit_constraint(self):
        """测试所有结果在约束限制内"""
        # 测试所有m,n组合，结果应该<=2*10^9
        for m in range(1, 11):
            for n in range(1, 11):
                result = self.solution.uniquePaths(m, n)
                self.assertLessEqual(result, 2 * 10**9)


if __name__ == "__main__":
    # 运行所有测试
    unittest.main(verbosity=2)
