import unittest
from typing import Dict


def climb_stairs(n: int) -> int:
    if n <= 2:
        return n
    prev_prev = 1  # f(n-2)
    prev = 2  # f(n-1)
    for i in range(3, n + 1):
        current = prev + prev_prev
        prev_prev = prev
        prev = current

    return prev


def climb_stairs_dp_array(n: int) -> int:
    if n <= 2:
        return n
    dp = [0] * (n + 1)
    dp[1] = 1  # Base case: 1 way to reach step 1
    dp[2] = 2  # Base case: 2 ways to reach step 2

    for i in range(3, n + 1):
        dp[i] = dp[i - 1] + dp[i - 2]

    return dp[n]


def climb_stairs_memoization(n: int) -> int:
    memo: Dict[int, int] = {}

    def helper(steps: int) -> int:
        if steps <= 2:
            return steps
        if steps in memo:
            return memo[steps]
        memo[steps] = helper(steps - 1) + helper(steps - 2)
        return memo[steps]

    return helper(n)


def climb_stairs_matrix_exponentiation(n: int) -> int:
    if n <= 2:
        return n

    def matrix_multiply(A, B):
        """Multiply two 2x2 matrices."""
        return [
            [
                A[0][0] * B[0][0] + A[0][1] * B[1][0],
                A[0][0] * B[0][1] + A[0][1] * B[1][1],
            ],
            [
                A[1][0] * B[0][0] + A[1][1] * B[1][0],
                A[1][0] * B[0][1] + A[1][1] * B[1][1],
            ],
        ]

    def matrix_power(matrix, power):
        if power == 1:
            return matrix

        result = [[1, 0], [0, 1]]  # Identity matrix
        base = matrix

        while power > 0:
            if power % 2 == 1:
                result = matrix_multiply(result, base)
            base = matrix_multiply(base, base)
            power //= 2

        return result

    base_matrix = [[1, 1], [1, 0]]
    result_matrix = matrix_power(base_matrix, n - 1)
    return result_matrix[0][0] * 2 + result_matrix[0][1] * 1


class TestClimbStairs(unittest.TestCase):
    """测试爬楼梯问题的所有解法"""

    def test_given_examples(self):
        """测试题目给出的示例"""
        # Example 1: n = 2
        self.assertEqual(climb_stairs(2), 2)
        self.assertEqual(climb_stairs_dp_array(2), 2)
        self.assertEqual(climb_stairs_memoization(2), 2)
        self.assertEqual(climb_stairs_matrix_exponentiation(2), 2)

        # Example 2: n = 3
        self.assertEqual(climb_stairs(3), 3)
        self.assertEqual(climb_stairs_dp_array(3), 3)
        self.assertEqual(climb_stairs_memoization(3), 3)
        self.assertEqual(climb_stairs_matrix_exponentiation(3), 3)

    def test_base_cases(self):
        """测试基本情况"""
        # n = 1
        self.assertEqual(climb_stairs(1), 1)
        self.assertEqual(climb_stairs_dp_array(1), 1)
        self.assertEqual(climb_stairs_memoization(1), 1)
        self.assertEqual(climb_stairs_matrix_exponentiation(1), 1)

        # n = 2
        self.assertEqual(climb_stairs(2), 2)
        self.assertEqual(climb_stairs_dp_array(2), 2)
        self.assertEqual(climb_stairs_memoization(2), 2)
        self.assertEqual(climb_stairs_matrix_exponentiation(2), 2)

    def test_small_values(self):
        """测试小数值"""
        expected = {1: 1, 2: 2, 3: 3, 4: 5, 5: 8, 6: 13, 7: 21, 8: 34, 9: 55, 10: 89}

        for n, expected_value in expected.items():
            with self.subTest(n=n):
                self.assertEqual(climb_stairs(n), expected_value)
                self.assertEqual(climb_stairs_dp_array(n), expected_value)
                self.assertEqual(climb_stairs_memoization(n), expected_value)
                self.assertEqual(climb_stairs_matrix_exponentiation(n), expected_value)

    def test_medium_values(self):
        """测试中等数值"""
        expected = {15: 987, 20: 10946, 25: 121393, 30: 1346269}

        for n, expected_value in expected.items():
            with self.subTest(n=n):
                self.assertEqual(climb_stairs(n), expected_value)
                self.assertEqual(climb_stairs_dp_array(n), expected_value)
                self.assertEqual(climb_stairs_memoization(n), expected_value)
                self.assertEqual(climb_stairs_matrix_exponentiation(n), expected_value)

    def test_constraint_boundary(self):
        """测试约束边界值"""
        # n = 45 (最大值)
        expected_45 = 1836311903  # Fibonacci(46)
        self.assertEqual(climb_stairs(45), expected_45)
        self.assertEqual(climb_stairs_dp_array(45), expected_45)
        self.assertEqual(climb_stairs_memoization(45), expected_45)
        self.assertEqual(climb_stairs_matrix_exponentiation(45), expected_45)

    def test_all_methods_consistent(self):
        """测试所有方法返回一致的结果"""
        test_values = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 15, 20, 25, 30, 35, 40, 45]

        for n in test_values:
            with self.subTest(n=n):
                result1 = climb_stairs(n)
                result2 = climb_stairs_dp_array(n)
                result3 = climb_stairs_memoization(n)
                result4 = climb_stairs_matrix_exponentiation(n)

                self.assertEqual(result1, result2)
                self.assertEqual(result2, result3)
                self.assertEqual(result3, result4)
                self.assertEqual(result4, result1)

    def test_fibonacci_sequence(self):
        """验证结果符合斐波那契数列规律"""
        # 爬楼梯问题实际上是斐波那契数列：f(n) = f(n-1) + f(n-2)
        # 其中 f(1)=1, f(2)=2
        results = []
        for n in range(1, 11):
            results.append(climb_stairs(n))

        # 验证每个数是前两个数之和
        for i in range(2, len(results)):
            self.assertEqual(results[i], results[i - 1] + results[i - 2])

        # 验证序列
        expected = [1, 2, 3, 5, 8, 13, 21, 34, 55, 89]
        self.assertEqual(results, expected)

    def test_performance_small(self):
        """性能测试：小数值应该快速完成"""
        import time

        n = 45
        start = time.time()
        climb_stairs(n)
        end = time.time()
        self.assertLess(end - start, 0.001)  # 应该很快完成


if __name__ == "__main__":
    # 运行所有测试
    unittest.main(verbosity=2)
