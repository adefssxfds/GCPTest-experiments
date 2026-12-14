import unittest
import math
import random


# 这里复制您提供的两种实现
def my_sqrt(x: int) -> int:
    if x < 2:
        return x

    left, right = 1, x // 2

    while left <= right:
        mid = (left + right) // 2
        square = mid * mid

        if square == x:
            return mid
        elif square < x:
            left = mid + 1
            result = mid  # Keep track of valid result
        else:
            right = mid - 1

    return right  # or result


def my_sqrt_newton(x: int) -> int:
    if x < 2:
        return x
    guess = x

    while guess * guess > x:
        guess = (guess + x // guess) // 2

    return guess


class TestMySqrt(unittest.TestCase):
    """测试平方根计算功能"""

    def test_example_1(self):
        """测试示例1: x=4 -> 2"""
        self.assertEqual(my_sqrt(4), 2)
        self.assertEqual(my_sqrt_newton(4), 2)

    def test_example_2(self):
        """测试示例2: x=8 -> 2"""
        self.assertEqual(my_sqrt(8), 2)
        self.assertEqual(my_sqrt_newton(8), 2)

    def test_zero(self):
        """测试0的平方根"""
        self.assertEqual(my_sqrt(0), 0)
        self.assertEqual(my_sqrt_newton(0), 0)

    def test_one(self):
        """测试1的平方根"""
        self.assertEqual(my_sqrt(1), 1)
        self.assertEqual(my_sqrt_newton(1), 1)

    def test_perfect_squares(self):
        """测试完全平方数"""
        perfect_squares = [
            (0, 0),
            (1, 1),
            (4, 2),
            (9, 3),
            (16, 4),
            (25, 5),
            (36, 6),
            (49, 7),
            (64, 8),
            (81, 9),
            (100, 10),
            (121, 11),
            (144, 12),
            (169, 13),
            (196, 14),
            (225, 15),
            (256, 16),
            (289, 17),
            (324, 18),
            (361, 19),
            (400, 20),
        ]

        for x, expected in perfect_squares:
            with self.subTest(x=x):
                self.assertEqual(my_sqrt(x), expected)
                self.assertEqual(my_sqrt_newton(x), expected)

    def test_non_perfect_squares(self):
        """测试非完全平方数"""
        test_cases = [
            (2, 1),
            (3, 1),
            (5, 2),
            (6, 2),
            (7, 2),
            (8, 2),
            (10, 3),
            (11, 3),
            (12, 3),
            (13, 3),
            (14, 3),
            (15, 3),
            (17, 4),
            (18, 4),
            (19, 4),
            (20, 4),
            (24, 4),
            (26, 5),
            (35, 5),
            (48, 6),
            (50, 7),
            (63, 7),
            (80, 8),
            (99, 9),
        ]

        for x, expected in test_cases:
            with self.subTest(x=x):
                self.assertEqual(my_sqrt(x), expected)
                self.assertEqual(my_sqrt_newton(x), expected)

    def test_large_numbers(self):
        """测试大数字"""
        test_cases = [
            (10**6, 1000),
            (10**8, 10000),
            (10**10, 100000),
            (10**12, 1000000),
            (2**31 - 1, 46340),  # 最大约束
            (2**30, 32768),
            (2**20, 1024),
        ]

        for x, expected in test_cases:
            with self.subTest(x=x):
                self.assertEqual(my_sqrt(x), expected)
                self.assertEqual(my_sqrt_newton(x), expected)

    def test_boundary_values(self):
        """测试边界值"""
        test_cases = [
            (0, 0),
            (1, 1),
            (2, 1),
            (3, 1),
            (4, 2),
            (2147483647, 46340),  # 2^31 - 1
            (2147483646, 46340),
            (2147483645, 46340),
            (2147395600, 46340),  # 46340^2
            (2147395599, 46339),
        ]

        for x, expected in test_cases:
            with self.subTest(x=x):
                self.assertEqual(my_sqrt(x), expected)
                self.assertEqual(my_sqrt_newton(x), expected)

    def test_random_numbers(self):
        """测试随机数字"""
        for _ in range(50):
            x = random.randint(0, 2**31 - 1)
            expected = int(math.sqrt(x))

            with self.subTest(x=x):
                self.assertEqual(my_sqrt(x), expected)
                self.assertEqual(my_sqrt_newton(x), expected)

    def test_consecutive_numbers(self):
        """测试连续数字"""
        for x in range(1000):
            expected = int(math.sqrt(x))
            self.assertEqual(my_sqrt(x), expected)
            self.assertEqual(my_sqrt_newton(x), expected)

    def test_all_implementations_consistent(self):
        """测试两种实现的一致性"""
        for _ in range(100):
            x = random.randint(0, 2**31 - 1)
            result1 = my_sqrt(x)
            result2 = my_sqrt_newton(x)
            self.assertEqual(result1, result2)

    def test_result_range(self):
        """测试结果范围正确性"""
        for _ in range(50):
            x = random.randint(0, 2**31 - 1)
            result = my_sqrt(x)

            # 结果应该非负
            self.assertGreaterEqual(result, 0)

            # 结果应该满足 result^2 <= x < (result+1)^2
            self.assertLessEqual(result * result, x)
            self.assertGreater((result + 1) * (result + 1), x)

            # 同样测试牛顿法
            result = my_sqrt_newton(x)
            self.assertGreaterEqual(result, 0)
            self.assertLessEqual(result * result, x)
            self.assertGreater((result + 1) * (result + 1), x)

    def test_large_perfect_squares(self):
        """测试大完全平方数"""
        large_squares = [
            (46340**2, 46340),
            (32768**2, 32768),
            (10000**2, 10000),
            (5000**2, 5000),
            (1000**2, 1000),
        ]

        for x, expected in large_squares:
            with self.subTest(x=x):
                self.assertEqual(my_sqrt(x), expected)
                self.assertEqual(my_sqrt_newton(x), expected)

    def test_just_below_perfect_squares(self):
        """测试比完全平方数小1的数字"""
        for n in [2, 3, 5, 10, 20, 50, 100, 500, 1000, 5000, 10000, 46340]:
            x = n * n - 1
            expected = n - 1 if n > 0 else 0
            with self.subTest(x=x):
                self.assertEqual(my_sqrt(x), expected)
                self.assertEqual(my_sqrt_newton(x), expected)

    def test_just_above_perfect_squares(self):
        """测试比完全平方数大1的数字"""
        for n in [1, 2, 3, 5, 10, 20, 50, 100, 500, 1000, 5000, 10000, 46340]:
            x = n * n + 1
            expected = n
            if x <= 2**31 - 1:
                with self.subTest(x=x):
                    self.assertEqual(my_sqrt(x), expected)
                    self.assertEqual(my_sqrt_newton(x), expected)

    def test_small_numbers(self):
        """测试小数字"""
        for x in range(100):
            expected = int(math.sqrt(x))
            self.assertEqual(my_sqrt(x), expected)
            self.assertEqual(my_sqrt_newton(x), expected)

    def test_two_powers(self):
        """测试2的幂"""
        test_cases = [
            (2**0, 1),
            (2**1, 1),
            (2**2, 2),
            (2**3, 2),
            (2**4, 4),
            (2**5, 5),
            (2**6, 8),
            (2**7, 11),
            (2**8, 16),
            (2**9, 22),
            (2**10, 32),
            (2**15, 181),
            (2**20, 1024),
            (2**25, 5792),
            (2**30, 32768),
        ]

        for x, expected in test_cases:
            with self.subTest(x=x):
                self.assertEqual(my_sqrt(x), expected)
                self.assertEqual(my_sqrt_newton(x), expected)


class TestMySqrtEdgeCases(unittest.TestCase):
    """测试边界情况和异常处理"""

    def test_minimum_value(self):
        """测试最小值"""
        self.assertEqual(my_sqrt(0), 0)
        self.assertEqual(my_sqrt_newton(0), 0)

    def test_maximum_value(self):
        """测试最大值 (2^31 - 1)"""
        max_x = 2**31 - 1
        expected = 46340
        self.assertEqual(my_sqrt(max_x), expected)
        self.assertEqual(my_sqrt_newton(max_x), expected)

    def test_values_around_max(self):
        """测试最大值附近的数值"""
        max_x = 2**31 - 1
        for i in range(-10, 11):
            x = max_x + i
            if 0 <= x <= 2**31 - 1:
                expected = int(math.sqrt(x))
                with self.subTest(x=x):
                    self.assertEqual(my_sqrt(x), expected)
                    self.assertEqual(my_sqrt_newton(x), expected)

    def test_input_type(self):
        """测试输入类型"""
        # 测试整数输入
        for x in [0, 1, 2, 10, 100]:
            self.assertIsInstance(my_sqrt(x), int)
            self.assertIsInstance(my_sqrt_newton(x), int)

    def test_no_overflow(self):
        """测试避免溢出"""
        # 测试大数字的乘法不会溢出
        x = 2**31 - 1
        result1 = my_sqrt(x)
        result2 = my_sqrt_newton(x)

        # 两个实现应该产生相同的结果
        self.assertEqual(result1, result2)

        # 验证结果正确
        self.assertLessEqual(result1 * result1, x)
        self.assertGreater((result1 + 1) * (result1 + 1), x)


class TestMySqrtPerformance(unittest.TestCase):
    """性能测试"""

    def test_binary_search_performance(self):
        """测试二分查找方法的性能"""
        import time

        # 测试各种规模
        test_values = [10**i for i in range(1, 10)] + [2**31 - 1]

        for x in test_values:
            start = time.time()
            result = my_sqrt(x)
            elapsed = time.time() - start

            # 每个计算应该在合理时间内完成
            self.assertLess(elapsed, 0.01)
            self.assertEqual(result, int(math.sqrt(x)))

    def test_newton_performance(self):
        """测试牛顿法的性能"""
        import time

        test_values = [10**i for i in range(1, 10)] + [2**31 - 1]

        for x in test_values:
            start = time.time()
            result = my_sqrt_newton(x)
            elapsed = time.time() - start

            # 每个计算应该在合理时间内完成
            self.assertLess(elapsed, 0.01)
            self.assertEqual(result, int(math.sqrt(x)))

    def test_performance_comparison(self):
        """比较两种方法的性能"""
        import time

        x = 2**31 - 1

        # 测试二分查找
        start = time.time()
        for _ in range(1000):
            my_sqrt(x)
        binary_time = time.time() - start

        # 测试牛顿法
        start = time.time()
        for _ in range(1000):
            my_sqrt_newton(x)
        newton_time = time.time() - start

        # 两种方法都应该很快
        self.assertLess(binary_time, 1.0)
        self.assertLess(newton_time, 1.0)

    def test_repeated_calls(self):
        """测试重复调用"""
        import time

        # 测试大量随机调用
        start = time.time()
        for _ in range(10000):
            x = random.randint(0, 10000)
            result1 = my_sqrt(x)
            result2 = my_sqrt_newton(x)
            self.assertEqual(result1, result2)
        elapsed = time.time() - start

        # 10000次调用应该在合理时间内完成
        self.assertLess(elapsed, 0.5)


class TestMySqrtComprehensive(unittest.TestCase):
    """综合测试"""

    def test_all_values_up_to_1000(self):
        """测试0到1000的所有值"""
        for x in range(1001):
            expected = int(math.sqrt(x))
            with self.subTest(x=x):
                self.assertEqual(my_sqrt(x), expected)
                self.assertEqual(my_sqrt_newton(x), expected)

    def test_random_selection(self):
        """测试随机选择的值"""
        import random

        # 生成测试值：包括小值、中等值、大值和边界值
        test_values = set()

        # 小值
        test_values.update(range(0, 100))

        # 中等值
        test_values.update(random.sample(range(100, 10000), 50))

        # 大值
        test_values.update(random.sample(range(10000, 2**31 - 1), 50))

        # 边界值
        test_values.add(0)
        test_values.add(1)
        test_values.add(2)
        test_values.add(2**31 - 1)
        test_values.add(2**31 - 2)

        for x in test_values:
            expected = int(math.sqrt(x))
            with self.subTest(x=x):
                self.assertEqual(my_sqrt(x), expected)
                self.assertEqual(my_sqrt_newton(x), expected)

    def test_property_based(self):
        """基于属性的测试"""
        for _ in range(100):
            x = random.randint(0, 2**31 - 1)

            # 测试两个实现
            result1 = my_sqrt(x)
            result2 = my_sqrt_newton(x)

            # 结果应该相等
            self.assertEqual(result1, result2)

            # 结果应该满足性质：result^2 <= x < (result+1)^2
            self.assertLessEqual(result1 * result1, x)
            self.assertGreater((result1 + 1) * (result1 + 1), x)

            # 结果应该是非负整数
            self.assertIsInstance(result1, int)
            self.assertGreaterEqual(result1, 0)


if __name__ == "__main__":
    # 运行所有测试
    unittest.main(verbosity=2)
