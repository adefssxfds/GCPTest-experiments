import unittest


def my_sqrt(x: int) -> int:
    """
    二分查找法求平方根（向下取整）
    时间复杂度: O(log x)
    空间复杂度: O(1)
    """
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
        else:
            right = mid - 1
    
    return right


def my_sqrt_newton(x: int) -> int:
    """
    牛顿迭代法求平方根（向下取整）
    时间复杂度: O(log x)
    空间复杂度: O(1)
    """
    if x < 2:
        return x
    guess = x
    
    while guess * guess > x:
        guess = (guess + x // guess) // 2
    
    return guess


class TestMySqrt(unittest.TestCase):
    
    def setUp(self):
        """定义测试用例：(输入x, 期望输出, 说明)"""
        self.test_cases = [
            # (x, expected, description)
            (0, 0, "边界值：x = 0"),
            (1, 1, "边界值：x = 1"),
            (2, 1, "非完全平方数：√2 ≈ 1.414 → 1"),
            (3, 1, "非完全平方数：√3 ≈ 1.732 → 1"),
            (4, 2, "完全平方数：√4 = 2"),
            (8, 2, "题目示例：√8 ≈ 2.828 → 2"),
            (9, 3, "完全平方数：√9 = 3"),
            (15, 3, "非完全平方数：√15 ≈ 3.873 → 3"),
            (16, 4, "完全平方数：√16 = 4"),
            (24, 4, "非完全平方数：√24 ≈ 4.899 → 4"),
            (25, 5, "完全平方数：√25 = 5"),
            (26, 5, "非完全平方数：√26 ≈ 5.099 → 5"),
            (35, 5, "非完全平方数：√35 ≈ 5.916 → 5"),
            (36, 6, "完全平方数：√36 = 6"),
            (48, 6, "非完全平方数：√48 ≈ 6.928 → 6"),
            (49, 7, "完全平方数：√49 = 7"),
            (80, 8, "非完全平方数：√80 ≈ 8.944 → 8"),
            (81, 9, "完全平方数：√81 = 9"),
            (99, 9, "非完全平方数：√99 ≈ 9.950 → 9"),
            (100, 10, "完全平方数：√100 = 10"),
            (101, 10, "完全平方数+1：√101 ≈ 10.050 → 10"),
            (121, 11, "完全平方数：√121 = 11"),
            (144, 12, "完全平方数：√144 = 12"),
            (169, 13, "完全平方数：√169 = 13"),
            (196, 14, "完全平方数：√196 = 14"),
            (225, 15, "完全平方数：√225 = 15"),
            (400, 20, "完全平方数：√400 = 20"),
            (1000, 31, "较大数：√1000 ≈ 31.623 → 31"),
            (10000, 100, "较大数：√10000 = 100"),
            (2147395600, 46340, "接近2^31-1的完全平方数：46340² = 2147395600"),
            (2147483647, 46340, "最大值 2^31-1：√2147483647 ≈ 46340.95 → 46340"),
        ]
    
    def _run_test_for_method(self, method):
        """辅助方法：对指定函数运行所有测试用例"""
        for x, expected, description in self.test_cases:
            with self.subTest(method=method.__name__, x=x, description=description):
                result = method(x)
                self.assertEqual(
                    result, expected,
                    f"x={x} ({description})，期望 {expected}，实际 {result}"
                )
    
    def test_my_sqrt_binary_search(self):
        """测试二分查找解法"""
        self._run_test_for_method(my_sqrt)
    
    def test_my_sqrt_newton(self):
        """测试牛顿迭代解法"""
        self._run_test_for_method(my_sqrt_newton)
    
    def test_both_methods_consistency(self):
        """验证两种方法对所有用例输出一致"""
        for x, expected, description in self.test_cases:
            with self.subTest(x=x, description=description):
                result1 = my_sqrt(x)
                result2 = my_sqrt_newton(x)
                self.assertEqual(result1, result2, f"两种方法结果不一致: x={x}")
                self.assertEqual(result1, expected)
    
    def test_result_is_non_negative(self):
        """验证所有返回结果都是非负整数"""
        for x, _, _ in self.test_cases:
            with self.subTest(x=x):
                self.assertGreaterEqual(my_sqrt(x), 0)
                self.assertGreaterEqual(my_sqrt_newton(x), 0)
    
    def test_result_squared_le_x(self):
        """验证返回结果的平方 <= x（向下取整的定义）"""
        for x, _, _ in self.test_cases:
            with self.subTest(x=x):
                result = my_sqrt(x)
                self.assertLessEqual(result * result, x)
                # 验证 (result + 1)² > x，即 result 确实是向下取整
                self.assertGreater((result + 1) * (result + 1), x)
    
    def test_edge_cases(self):
        """测试边界情况"""
        # 最小值
        self.assertEqual(my_sqrt(0), 0)
        self.assertEqual(my_sqrt_newton(0), 0)
        
        # 1
        self.assertEqual(my_sqrt(1), 1)
        self.assertEqual(my_sqrt_newton(1), 1)
        
        # 2（第一个非完全平方数）
        self.assertEqual(my_sqrt(2), 1)
        self.assertEqual(my_sqrt_newton(2), 1)
        
        # 3
        self.assertEqual(my_sqrt(3), 1)
        self.assertEqual(my_sqrt_newton(3), 1)
    
    def test_perfect_squares(self):
        """测试一系列完全平方数"""
        for i in range(1, 51):
            x = i * i
            with self.subTest(x=x):
                self.assertEqual(my_sqrt(x), i)
                self.assertEqual(my_sqrt_newton(x), i)
    
    def test_consecutive_numbers_around_square(self):
        """测试完全平方数附近的连续数字"""
        for i in range(2, 30):
            square = i * i
            # square - 1 应该返回 i - 1
            self.assertEqual(my_sqrt(square - 1), i - 1)
            self.assertEqual(my_sqrt_newton(square - 1), i - 1)
            # square 应该返回 i
            self.assertEqual(my_sqrt(square), i)
            self.assertEqual(my_sqrt_newton(square), i)
            # square + 1 应该返回 i
            self.assertEqual(my_sqrt(square + 1), i)
            self.assertEqual(my_sqrt_newton(square + 1), i)
    
    def test_large_numbers_performance(self):
        """测试大数值的正确性和性能"""
        import time
        
        large_numbers = [
            1000000,      # 10^6
            100000000,    # 10^8
            1000000000,   # 10^9
            2147483647,   # 2^31 - 1
        ]
        
        for x in large_numbers:
            with self.subTest(x=x):
                # 测试二分查找法
                start = time.time()
                result1 = my_sqrt(x)
                time1 = time.time() - start
                self.assertLessEqual(result1 * result1, x)
                self.assertGreater((result1 + 1) * (result1 + 1), x)
                self.assertLess(time1, 0.1)  # 应该在0.1秒内完成
                
                # 测试牛顿法
                start = time.time()
                result2 = my_sqrt_newton(x)
                time2 = time.time() - start
                self.assertLessEqual(result2 * result2, x)
                self.assertGreater((result2 + 1) * (result2 + 1), x)
                self.assertLess(time2, 0.1)
                
                # 两种方法结果一致
                self.assertEqual(result1, result2)
    
    def test_no_overflow_in_binary_search(self):
        """验证二分查找中 mid*mid 不会溢出（Python的int不会溢出，但逻辑上要注意）"""
        # 在 Python 中 int 是任意精度的，不会溢出
        # 但我们要验证逻辑正确性
        x = 2147483647
        result = my_sqrt(x)
        self.assertEqual(result, 46340)
        self.assertLessEqual(result * result, x)
    
    def test_newton_method_convergence(self):
        """验证牛顿法的收敛性"""
        x = 1000
        guess = x
        iterations = 0
        
        while guess * guess > x:
            new_guess = (guess + x // guess) // 2
            self.assertLessEqual(new_guess, guess)  # 每次迭代 guess 应该减小或不变
            guess = new_guess
            iterations += 1
        
        # 牛顿法应该在很少的迭代次数内收敛
        self.assertLess(iterations, 20)
        self.assertEqual(guess, my_sqrt_newton(x))


if __name__ == "__main__":
    unittest.main(verbosity=2)