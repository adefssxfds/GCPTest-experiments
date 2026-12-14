import unittest
from typing import Dict


def climb_stairs(n: int) -> int:
    """
    迭代 + 空间优化解法：只保留前两个状态
    时间复杂度: O(n)
    空间复杂度: O(1)
    """
    if n <= 2:
        return n
    prev_prev = 1  # f(n-2)
    prev = 2       # f(n-1)
    for i in range(3, n + 1):
        current = prev + prev_prev
        prev_prev = prev
        prev = current
    
    return prev


def climb_stairs_dp_array(n: int) -> int:
    """
    DP数组解法：用数组保存所有状态
    时间复杂度: O(n)
    空间复杂度: O(n)
    """
    if n <= 2:
        return n
    dp = [0] * (n + 1)
    dp[1] = 1  # Base case: 1 way to reach step 1
    dp[2] = 2  # Base case: 2 ways to reach step 2

    for i in range(3, n + 1):
        dp[i] = dp[i - 1] + dp[i - 2]
    
    return dp[n]


def climb_stairs_memoization(n: int) -> int:
    """
    记忆化递归解法：自顶向下 + 缓存
    时间复杂度: O(n)
    空间复杂度: O(n)
    """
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
    """
    矩阵快速幂解法：利用斐波那契数列的矩阵表示
    时间复杂度: O(log n)
    空间复杂度: O(1)
    """
    if n <= 2:
        return n
    
    def matrix_multiply(A, B):
        """Multiply two 2x2 matrices."""
        return [
            [A[0][0] * B[0][0] + A[0][1] * B[1][0], A[0][0] * B[0][1] + A[0][1] * B[1][1]],
            [A[1][0] * B[0][0] + A[1][1] * B[1][0], A[1][0] * B[0][1] + A[1][1] * B[1][1]]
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
    
    def setUp(self):
        """定义测试用例：(n, expected_output, description)"""
        self.test_cases = [
            # 题目示例
            (2, 2, "题目示例1：2阶楼梯，2种走法"),
            (3, 3, "题目示例2：3阶楼梯，3种走法"),
            
            # 边界情况
            (1, 1, "1阶楼梯，只有1种走法（走1步）"),
            (45, 1836311903, "最大输入n=45，结果应为1836311903"),
            
            # 小数值验证
            (4, 5, "4阶楼梯：1+1+1+1, 1+1+2, 1+2+1, 2+1+1, 2+2"),
            (5, 8, "5阶楼梯，8种走法"),
            (6, 13, "6阶楼梯，13种走法"),
            (7, 21, "7阶楼梯，21种走法"),
            (8, 34, "8阶楼梯，34种走法"),
            (9, 55, "9阶楼梯，55种走法"),
            (10, 89, "10阶楼梯，89种走法"),
            
            # 斐波那契数列验证（f(n) = f(n-1) + f(n-2)）
            (11, 144, "11阶楼梯，144种走法"),
            (12, 233, "12阶楼梯，233种走法"),
            (15, 987, "15阶楼梯，987种走法"),
            (20, 10946, "20阶楼梯，10946种走法"),
            (25, 121393, "25阶楼梯，121393种走法"),
            (30, 1346269, "30阶楼梯，1346269种走法"),
            (35, 14930352, "35阶楼梯，14930352种走法"),
            (40, 165580141, "40阶楼梯，165580141种走法"),
        ]
    
    def _run_test_for_method(self, method):
        """辅助方法：对指定函数运行所有测试用例"""
        for n, expected, description in self.test_cases:
            with self.subTest(method=method.__name__, n=n, description=description):
                result = method(n)
                self.assertIsInstance(result, int)
                self.assertEqual(result, expected,
                               f"n={n} ({description})，期望 {expected}，实际 {result}")
    
    def test_climb_stairs_iterative(self):
        """测试迭代 + 空间优化解法"""
        self._run_test_for_method(climb_stairs)
    
    def test_climb_stairs_dp_array(self):
        """测试DP数组解法"""
        self._run_test_for_method(climb_stairs_dp_array)
    
    def test_climb_stairs_memoization(self):
        """测试记忆化递归解法"""
        self._run_test_for_method(climb_stairs_memoization)
    
    def test_climb_stairs_matrix_exponentiation(self):
        """测试矩阵快速幂解法"""
        self._run_test_for_method(climb_stairs_matrix_exponentiation)
    
    def test_all_methods_consistency(self):
        """验证四种方法对所有用例输出一致"""
        for n, expected, description in self.test_cases:
            with self.subTest(n=n, description=description):
                result1 = climb_stairs(n)
                result2 = climb_stairs_dp_array(n)
                result3 = climb_stairs_memoization(n)
                result4 = climb_stairs_matrix_exponentiation(n)
                
                self.assertEqual(result1, result2,
                               f"迭代与DP数组结果不一致: n={n}")
                self.assertEqual(result1, result3,
                               f"迭代与记忆化递归结果不一致: n={n}")
                self.assertEqual(result1, result4,
                               f"迭代与矩阵快速幂结果不一致: n={n}")
                self.assertEqual(result1, expected)
    
    def test_example_1(self):
        """测试题目示例1"""
        n = 2
        expected = 2
        self.assertEqual(climb_stairs(n), expected)
        self.assertEqual(climb_stairs_dp_array(n), expected)
        self.assertEqual(climb_stairs_memoization(n), expected)
        self.assertEqual(climb_stairs_matrix_exponentiation(n), expected)
    
    def test_example_2(self):
        """测试题目示例2"""
        n = 3
        expected = 3
        self.assertEqual(climb_stairs(n), expected)
        self.assertEqual(climb_stairs_dp_array(n), expected)
        self.assertEqual(climb_stairs_memoization(n), expected)
        self.assertEqual(climb_stairs_matrix_exponentiation(n), expected)
    
    def test_base_cases(self):
        """测试基础情况 n=1 和 n=2"""
        self.assertEqual(climb_stairs(1), 1)
        self.assertEqual(climb_stairs(2), 2)
        
        self.assertEqual(climb_stairs_dp_array(1), 1)
        self.assertEqual(climb_stairs_dp_array(2), 2)
        
        self.assertEqual(climb_stairs_memoization(1), 1)
        self.assertEqual(climb_stairs_memoization(2), 2)
        
        self.assertEqual(climb_stairs_matrix_exponentiation(1), 1)
        self.assertEqual(climb_stairs_matrix_exponentiation(2), 2)
    
    def test_fibonacci_sequence(self):
        """验证结果符合斐波那契数列规律: f(n) = f(n-1) + f(n-2)"""
        # 爬楼梯问题的解就是斐波那契数列的第 n+1 项
        # f(1)=1, f(2)=2, f(3)=3, f(4)=5, f(5)=8, ...
        prev2, prev1 = 1, 2
        for n in range(3, 15):
            expected = prev1 + prev2
            with self.subTest(n=n):
                self.assertEqual(climb_stairs(n), expected)
                self.assertEqual(climb_stairs_dp_array(n), expected)
                self.assertEqual(climb_stairs_memoization(n), expected)
                self.assertEqual(climb_stairs_matrix_exponentiation(n), expected)
            prev2, prev1 = prev1, expected
    
    def test_maximum_constraint(self):
        """测试最大约束 n=45"""
        n = 45
        expected = 1836311903  # 斐波那契数列第46项
        
        self.assertEqual(climb_stairs(n), expected)
        self.assertEqual(climb_stairs_dp_array(n), expected)
        self.assertEqual(climb_stairs_memoization(n), expected)
        self.assertEqual(climb_stairs_matrix_exponentiation(n), expected)
    
    def test_result_is_positive_integer(self):
        """验证所有结果都是正整数"""
        for n in range(1, 46):
            with self.subTest(n=n):
                self.assertGreater(climb_stairs(n), 0)
                self.assertGreater(climb_stairs_dp_array(n), 0)
                self.assertGreater(climb_stairs_memoization(n), 0)
                self.assertGreater(climb_stairs_matrix_exponentiation(n), 0)
    
    def test_monotonic_increasing(self):
        """验证结果是单调递增的"""
        prev = 0
        for n in range(1, 46):
            result = climb_stairs(n)
            with self.subTest(n=n):
                self.assertGreater(result, prev, f"n={n} 的结果应该大于 n={n-1} 的结果")
            prev = result
    
    def test_matrix_exponentiation_edge_cases(self):
        """测试矩阵快速幂的边界情况"""
        # n=1 和 n=2 应该直接返回，不进入矩阵计算
        self.assertEqual(climb_stairs_matrix_exponentiation(1), 1)
        self.assertEqual(climb_stairs_matrix_exponentiation(2), 2)
        
        # n=3 开始使用矩阵计算
        self.assertEqual(climb_stairs_matrix_exponentiation(3), 3)
    
    def test_memoization_cache_effectiveness(self):
        """测试记忆化递归的缓存效果"""
        # 多次调用相同的n，第二次应该从缓存中读取
        n = 20
        expected = 10946
        
        # 第一次调用
        result1 = climb_stairs_memoization(n)
        self.assertEqual(result1, expected)
        
        # 第二次调用（内部缓存应该生效）
        result2 = climb_stairs_memoization(n)
        self.assertEqual(result2, expected)
    
    def test_no_integer_overflow(self):
        """验证在约束范围内不会发生整数溢出"""
        # Python的int是任意精度的，但我们要确保结果合理
        for n in range(1, 46):
            result = climb_stairs(n)
            with self.subTest(n=n):
                # 结果应该小于2^31（32位有符号整数上限）
                self.assertLess(result, 2**31)


if __name__ == "__main__":
    unittest.main(verbosity=2)