import unittest


class Solution(object):
    def uniquePaths(self, m, n):
        """
        :type m: int
        :type n: int
        :rtype: int
        """
        dp = [[0 for _ in range(n)] for _ in range(m)]
        for index in range(m):
            dp[index][0] = 1

        for index in range(n):
            dp[0][index] = 1

        for index_i in range(1, m):
            for index_j in range(1, n):
                dp[index_i][index_j] = dp[index_i-1][index_j] + dp[index_i][index_j-1]

        return dp[m-1][n-1]


class TestUniquePaths(unittest.TestCase):

    def setUp(self):
        """在每个测试方法执行前创建 Solution 实例"""
        self.solution = Solution()

    def assertUniquePaths(self, m, n, expected):
        """辅助方法：验证 uniquePaths 结果"""
        result = self.solution.uniquePaths(m, n)
        self.assertEqual(result, expected,
                        f"Input: m={m}, n={n}\n"
                        f"Expected: {expected}\n"
                        f"Got: {result}")

    def test_example_1(self):
        """测试示例1：m=3, n=7"""
        self.assertUniquePaths(3, 7, 28)

    def test_example_2(self):
        """测试示例2：m=3, n=2"""
        self.assertUniquePaths(3, 2, 3)

    def test_1x1_grid(self):
        """测试1x1网格（起点即终点）"""
        self.assertUniquePaths(1, 1, 1)

    def test_1xn_grid(self):
        """测试1xn网格（只有一行，只能向右走）"""
        self.assertUniquePaths(1, 5, 1)
        self.assertUniquePaths(1, 10, 1)

    def test_mx1_grid(self):
        """测试mx1网格（只有一列，只能向下走）"""
        self.assertUniquePaths(5, 1, 1)
        self.assertUniquePaths(10, 1, 1)

    def test_2x2_grid(self):
        """测试2x2网格"""
        # 路径：右->下 或 下->右
        self.assertUniquePaths(2, 2, 2)

    def test_3x3_grid(self):
        """测试3x3网格"""
        # 路径数 = C(4,2) = 6
        self.assertUniquePaths(3, 3, 6)

    def test_4x4_grid(self):
        """测试4x4网格"""
        # 路径数 = C(6,3) = 20
        self.assertUniquePaths(4, 4, 20)

    def test_symmetric_grid(self):
        """测试对称性：m,n 和 n,m 结果应相同"""
        self.assertEqual(
            self.solution.uniquePaths(3, 5),
            self.solution.uniquePaths(5, 3)
        )

    def test_3x4_grid(self):
        """测试3x4网格"""
        # 路径数 = C(5,2) = 10
        self.assertUniquePaths(3, 4, 10)

    def test_4x3_grid(self):
        """测试4x3网格"""
        # 路径数 = C(5,2) = 10
        self.assertUniquePaths(4, 3, 10)

    def test_2x5_grid(self):
        """测试2x5网格"""
        # 路径数 = C(5,1) = 5
        self.assertUniquePaths(2, 5, 5)

    def test_5x2_grid(self):
        """测试5x2网格"""
        # 路径数 = C(5,1) = 5
        self.assertUniquePaths(5, 2, 5)

    def test_3x6_grid(self):
        """测试3x6网格"""
        # 路径数 = C(7,2) = 21
        self.assertUniquePaths(3, 6, 21)

    def test_6x3_grid(self):
        """测试6x3网格"""
        # 路径数 = C(7,2) = 21
        self.assertUniquePaths(6, 3, 21)

    def test_7x3_grid(self):
        """测试7x3网格（示例1的转置）"""
        self.assertUniquePaths(7, 3, 28)

    def test_larger_grid(self):
        """测试较大网格"""
        # 10x10 网格，路径数 = C(18,9) = 48620
        self.assertUniquePaths(10, 10, 48620)

    def test_maximum_constraints(self):
        """测试最大约束（100x100）"""
        # 路径数 = C(198,99)，结果应 <= 2*10^9
        result = self.solution.uniquePaths(100, 100)
        self.assertIsInstance(result, int)
        self.assertLessEqual(result, 2 * 10**9)
        self.assertGreater(result, 0)

    def test_result_type(self):
        """测试返回值类型"""
        result = self.solution.uniquePaths(3, 3)
        self.assertIsInstance(result, int)

    def test_result_positive(self):
        """测试返回值始终为正数"""
        for m in range(1, 6):
            for n in range(1, 6):
                result = self.solution.uniquePaths(m, n)
                self.assertGreaterEqual(result, 1,
                                       f"m={m}, n={n} 应至少有一条路径")


def print_dp_table(m, n):
    """辅助函数：打印DP表（用于演示）"""
    solution = Solution()
    dp = [[0 for _ in range(n)] for _ in range(m)]
    for index in range(m):
        dp[index][0] = 1
    for index in range(n):
        dp[0][index] = 1
    for index_i in range(1, m):
        for index_j in range(1, n):
            dp[index_i][index_j] = dp[index_i-1][index_j] + dp[index_i][index_j-1]

    print(f"\nDP Table (m={m}, n={n}):")
    for row in dp:
        print("  " + str(row))
    print(f"结果: {dp[m-1][n-1]}")


def run_manual_demo():
    """手动演示运行效果"""
    print("=" * 60)
    print("Unique Paths (不同路径) 测试演示")
    print("=" * 60)

    test_cases = [(3, 7), (3, 2), (3, 3), (4, 4)]

    for m, n in test_cases:
        print_dp_table(m, n)
        print("-" * 40)


if __name__ == "__main__":
    # 先运行演示
    run_manual_demo()

    # 再运行单元测试
    print("\n运行单元测试...")
    print("=" * 60)
    unittest.main(verbosity=2)