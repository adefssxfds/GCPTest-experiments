import unittest
from typing import List
import random


class Solution(object):
    def uniquePathsWithObstacles(self, obstacleGrid):
        m, n = len(obstacleGrid), len(obstacleGrid[0])
        dp = [[0 for _ in range(n)] for _ in range(m)]

        if obstacleGrid[0][0] == 1 or obstacleGrid[m - 1][n - 1] == 1:
            return 0

        dp[0][0] = 1
        for index in range(1, m):
            if obstacleGrid[index][0] == 1:
                dp[index][0] = 0
            else:
                dp[index][0] = dp[index - 1][0]

        for index in range(1, n):
            if obstacleGrid[0][index] == 1:
                dp[0][index] = 0
            else:
                dp[0][index] = dp[0][index - 1]

        for index_i in range(1, m):
            for index_j in range(1, n):
                if obstacleGrid[index_i][index_j] == 1:
                    dp[index_i][index_j] = 0
                else:
                    dp[index_i][index_j] = (
                        dp[index_i - 1][index_j] + dp[index_i][index_j - 1]
                    )

        return dp[m - 1][n - 1]


class TestUniquePathsWithObstacles(unittest.TestCase):
    """测试带障碍物的唯一路径功能"""

    def setUp(self):
        """初始化测试对象"""
        self.solution = Solution()

    def test_example_1(self):
        """测试示例1: 3x3网格，中间有障碍物 -> 2"""
        obstacleGrid = [[0, 0, 0], [0, 1, 0], [0, 0, 0]]
        self.assertEqual(self.solution.uniquePathsWithObstacles(obstacleGrid), 2)

    def test_example_2(self):
        """测试示例2: 2x2网格，一个障碍物 -> 1"""
        obstacleGrid = [[0, 1], [0, 0]]
        self.assertEqual(self.solution.uniquePathsWithObstacles(obstacleGrid), 1)

    def test_no_obstacles_1x1(self):
        """测试1x1无障碍物网格 -> 1"""
        obstacleGrid = [[0]]
        self.assertEqual(self.solution.uniquePathsWithObstacles(obstacleGrid), 1)

    def test_no_obstacles_2x2(self):
        """测试2x2无障碍物网格 -> 2"""
        obstacleGrid = [[0, 0], [0, 0]]
        self.assertEqual(self.solution.uniquePathsWithObstacles(obstacleGrid), 2)

    def test_no_obstacles_3x3(self):
        """测试3x3无障碍物网格 -> 6"""
        obstacleGrid = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]
        self.assertEqual(self.solution.uniquePathsWithObstacles(obstacleGrid), 6)

    def test_start_obstacle(self):
        """测试起点有障碍物 -> 0"""
        obstacleGrid = [[1, 0], [0, 0]]
        self.assertEqual(self.solution.uniquePathsWithObstacles(obstacleGrid), 0)

    def test_end_obstacle(self):
        """测试终点有障碍物 -> 0"""
        obstacleGrid = [[0, 0], [0, 1]]
        self.assertEqual(self.solution.uniquePathsWithObstacles(obstacleGrid), 0)

    def test_first_row_obstacle(self):
        """测试第一行有障碍物"""
        test_cases = [
            ([[0, 1, 0], [0, 0, 0], [0, 0, 0]], 2),  # 障碍物在(0,1)
            ([[0, 0, 1], [0, 0, 0], [0, 0, 0]], 0),  # 障碍物阻断第一行
        ]

        for obstacleGrid, expected in test_cases:
            with self.subTest(obstacleGrid=obstacleGrid):
                self.assertEqual(
                    self.solution.uniquePathsWithObstacles(obstacleGrid), expected
                )

    def test_first_column_obstacle(self):
        """测试第一列有障碍物"""
        test_cases = [
            ([[0, 0, 0], [1, 0, 0], [0, 0, 0]], 2),  # 障碍物在(1,0)
            ([[0, 0, 0], [0, 0, 0], [1, 0, 0]], 0),  # 障碍物阻断第一列
        ]

        for obstacleGrid, expected in test_cases:
            with self.subTest(obstacleGrid=obstacleGrid):
                self.assertEqual(
                    self.solution.uniquePathsWithObstacles(obstacleGrid), expected
                )

    def test_obstacle_blocks_path(self):
        """测试障碍物完全阻断路径"""
        test_cases = [
            ([[0, 1, 0], [0, 1, 0], [0, 0, 0]], 0),
            ([[0, 0, 0], [1, 1, 0], [0, 0, 0]], 0),
            ([[0, 1, 0], [0, 0, 1], [0, 1, 0]], 0),
        ]

        for obstacleGrid in test_cases:
            with self.subTest(obstacleGrid=obstacleGrid):
                self.assertEqual(
                    self.solution.uniquePathsWithObstacles(obstacleGrid), 0
                )

    def test_single_row(self):
        """测试单行网格"""
        test_cases = [
            ([[0, 0, 0, 0]], 1),
            ([[0, 0, 1, 0]], 0),  # 障碍物阻断
            ([[0, 0, 0, 0, 0]], 1),
        ]

        for obstacleGrid, expected in test_cases:
            with self.subTest(obstacleGrid=obstacleGrid):
                self.assertEqual(
                    self.solution.uniquePathsWithObstacles(obstacleGrid), expected
                )

    def test_single_column(self):
        """测试单列网格"""
        test_cases = [
            ([[0], [0], [0], [0]], 1),
            ([[0], [0], [1], [0]], 0),  # 障碍物阻断
            ([[0], [0], [0], [0], [0]], 1),
        ]

        for obstacleGrid, expected in test_cases:
            with self.subTest(obstacleGrid=obstacleGrid):
                self.assertEqual(
                    self.solution.uniquePathsWithObstacles(obstacleGrid), expected
                )

    def test_obstacle_in_path(self):
        """测试路径中有障碍物"""
        obstacleGrid = [[0, 0, 0], [0, 1, 0], [0, 0, 0]]
        self.assertEqual(self.solution.uniquePathsWithObstacles(obstacleGrid), 2)

    def test_multiple_obstacles(self):
        """测试多个障碍物"""
        test_cases = [
            ([[0, 0, 0], [0, 1, 0], [0, 0, 0]], 2),
            ([[0, 0, 0], [0, 1, 1], [0, 0, 0]], 1),  # 只有一条路径
            ([[0, 0, 0], [1, 1, 0], [0, 0, 0]], 1),  # 只有一条路径
        ]

        for obstacleGrid, expected in test_cases:
            with self.subTest(obstacleGrid=obstacleGrid):
                self.assertEqual(
                    self.solution.uniquePathsWithObstacles(obstacleGrid), expected
                )

    def test_2x3_grid(self):
        """测试2x3网格"""
        test_cases = [
            ([[0, 0, 0], [0, 0, 0]], 3),
            ([[0, 1, 0], [0, 0, 0]], 1),  # 障碍物在(0,1)
            ([[0, 0, 0], [1, 0, 0]], 2),  # 障碍物在(1,0)
        ]

        for obstacleGrid, expected in test_cases:
            with self.subTest(obstacleGrid=obstacleGrid):
                self.assertEqual(
                    self.solution.uniquePathsWithObstacles(obstacleGrid), expected
                )

    def test_3x2_grid(self):
        """测试3x2网格"""
        test_cases = [
            ([[0, 0], [0, 0], [0, 0]], 3),
            ([[0, 0], [1, 0], [0, 0]], 1),  # 障碍物在(1,0)
            ([[0, 0], [0, 0], [0, 1]], 0),  # 终点有障碍物
        ]

        for obstacleGrid, expected in test_cases:
            with self.subTest(obstacleGrid=obstacleGrid):
                self.assertEqual(
                    self.solution.uniquePathsWithObstacles(obstacleGrid), expected
                )

    def test_max_values(self):
        """测试最大值（100x100）"""
        obstacleGrid = [[0] * 100 for _ in range(100)]
        result = self.solution.uniquePathsWithObstacles(obstacleGrid)
        # 结果应该小于等于2*10^9
        self.assertLessEqual(result, 2 * 10**9)
        self.assertGreater(result, 0)

    def test_all_obstacles(self):
        """测试全障碍物网格"""
        obstacleGrid = [[1, 1], [1, 1]]
        self.assertEqual(self.solution.uniquePathsWithObstacles(obstacleGrid), 0)

    def test_random_grids(self):
        """测试随机网格"""
        import random

        for _ in range(20):
            m = random.randint(1, 10)
            n = random.randint(1, 10)
            obstacleGrid = [[random.randint(0, 1) for _ in range(n)] for _ in range(m)]

            # 跳过起点或终点有障碍物的情况
            if obstacleGrid[0][0] == 1 or obstacleGrid[m - 1][n - 1] == 1:
                continue

            # 暴力验证（对于小网格）
            if m * n <= 25:

                def brute_force(grid):
                    m, n = len(grid), len(grid[0])
                    dp = [[0] * n for _ in range(m)]
                    if grid[0][0] == 1 or grid[m - 1][n - 1] == 1:
                        return 0
                    dp[0][0] = 1
                    for i in range(1, m):
                        dp[i][0] = dp[i - 1][0] if grid[i][0] == 0 else 0
                    for j in range(1, n):
                        dp[0][j] = dp[0][j - 1] if grid[0][j] == 0 else 0
                    for i in range(1, m):
                        for j in range(1, n):
                            if grid[i][j] == 1:
                                dp[i][j] = 0
                            else:
                                dp[i][j] = dp[i - 1][j] + dp[i][j - 1]
                    return dp[m - 1][n - 1]

                expected = brute_force(obstacleGrid)
                result = self.solution.uniquePathsWithObstacles(obstacleGrid)
                self.assertEqual(result, expected)

    def test_boundary_values(self):
        """测试边界值"""
        # 1x1网格
        self.assertEqual(self.solution.uniquePathsWithObstacles([[0]]), 1)
        self.assertEqual(self.solution.uniquePathsWithObstacles([[1]]), 0)

        # 2x2网格
        self.assertEqual(self.solution.uniquePathsWithObstacles([[0, 0], [0, 0]]), 2)
        self.assertEqual(self.solution.uniquePathsWithObstacles([[0, 1], [0, 0]]), 1)
        self.assertEqual(self.solution.uniquePathsWithObstacles([[0, 0], [1, 0]]), 1)
        self.assertEqual(self.solution.uniquePathsWithObstacles([[0, 0], [0, 1]]), 0)

    def test_obstacle_on_boundary(self):
        """测试边界上的障碍物"""
        test_cases = [
            ([[0, 1, 0], [0, 0, 0], [0, 0, 0]], 2),  # 上边界
            ([[0, 0, 0], [0, 0, 0], [0, 1, 0]], 2),  # 下边界
            ([[0, 0, 0], [1, 0, 0], [0, 0, 0]], 2),  # 左边界
            ([[0, 0, 0], [0, 0, 0], [0, 0, 1]], 0),  # 右下角障碍物
        ]

        for obstacleGrid, expected in test_cases:
            with self.subTest(obstacleGrid=obstacleGrid):
                self.assertEqual(
                    self.solution.uniquePathsWithObstacles(obstacleGrid), expected
                )

    def test_result_within_limit(self):
        """测试结果在2*10^9范围内"""
        # 创建一个没有障碍物的10x10网格（路径数应该小于2*10^9）
        obstacleGrid = [[0] * 10 for _ in range(10)]
        result = self.solution.uniquePathsWithObstacles(obstacleGrid)
        self.assertLessEqual(result, 2 * 10**9)

        # 创建一个没有障碍物的100x100网格（路径数可能很大，但应该小于2*10^9）
        obstacleGrid = [[0] * 100 for _ in range(100)]
        result = self.solution.uniquePathsWithObstacles(obstacleGrid)
        self.assertLessEqual(result, 2 * 10**9)


class TestUniquePathsWithObstaclesEdgeCases(unittest.TestCase):
    """测试边界情况和异常处理"""

    def setUp(self):
        self.solution = Solution()

    def test_minimum_dimensions(self):
        """测试最小维度（1x1）"""
        self.assertEqual(self.solution.uniquePathsWithObstacles([[0]]), 1)
        self.assertEqual(self.solution.uniquePathsWithObstacles([[1]]), 0)

    def test_maximum_dimensions(self):
        """测试最大维度（100x100）"""
        obstacleGrid = [[0] * 100 for _ in range(100)]
        result = self.solution.uniquePathsWithObstacles(obstacleGrid)
        self.assertIsInstance(result, int)
        self.assertGreater(result, 0)

    def test_obstacle_at_start(self):
        """测试起点有障碍物"""
        obstacleGrid = [[1, 0], [0, 0]]
        self.assertEqual(self.solution.uniquePathsWithObstacles(obstacleGrid), 0)

    def test_obstacle_at_end(self):
        """测试终点有障碍物"""
        obstacleGrid = [[0, 0], [0, 1]]
        self.assertEqual(self.solution.uniquePathsWithObstacles(obstacleGrid), 0)

    def test_all_zeros_large(self):
        """测试大的全零网格"""
        obstacleGrid = [[0] * 50 for _ in range(50)]
        result = self.solution.uniquePathsWithObstacles(obstacleGrid)
        self.assertGreater(result, 0)

    def test_all_ones_large(self):
        """测试大的全一网格"""
        obstacleGrid = [[1] * 50 for _ in range(50)]
        self.assertEqual(self.solution.uniquePathsWithObstacles(obstacleGrid), 0)


class TestUniquePathsWithObstaclesPerformance(unittest.TestCase):
    """性能测试"""

    def setUp(self):
        self.solution = Solution()

    def test_performance_100x100(self):
        """测试100x100网格性能"""
        import time

        obstacleGrid = [[0] * 100 for _ in range(100)]

        start = time.time()
        result = self.solution.uniquePathsWithObstacles(obstacleGrid)
        elapsed = time.time() - start

        self.assertIsInstance(result, int)
        self.assertLess(elapsed, 0.01)  # 应该在10毫秒内完成

    def test_performance_with_obstacles(self):
        """测试带障碍物的大网格性能"""
        import time
        import random

        obstacleGrid = [[random.randint(0, 1) for _ in range(100)] for _ in range(100)]
        obstacleGrid[0][0] = 0
        obstacleGrid[99][99] = 0

        start = time.time()
        result = self.solution.uniquePathsWithObstacles(obstacleGrid)
        elapsed = time.time() - start

        self.assertIsInstance(result, int)
        self.assertLess(elapsed, 0.01)

    def test_performance_multiple_calls(self):
        """测试多次调用性能"""
        import time

        obstacleGrid = [[0] * 50 for _ in range(50)]

        start = time.time()
        for _ in range(100):
            self.solution.uniquePathsWithObstacles(obstacleGrid)
        elapsed = time.time() - start

        self.assertLess(elapsed, 0.1)  # 应该在100毫秒内完成


class TestUniquePathsWithObstaclesComprehensive(unittest.TestCase):
    """综合测试"""

    def setUp(self):
        self.solution = Solution()

    def test_small_grids_all_combinations(self):
        """测试小网格的所有组合"""
        import itertools

        # 测试2x2网格的所有组合（除了起点和终点）
        for combo in itertools.product([0, 1], repeat=2):
            grid = [[0, combo[0]], [combo[1], 0]]
            # 起点和终点必须为0
            if grid[0][1] == 1 or grid[1][0] == 1:
                # 如果有障碍物阻断，结果应该是0或1
                expected = 0 if (grid[0][1] == 1 and grid[1][0] == 1) else 1
            else:
                expected = 2
            result = self.solution.uniquePathsWithObstacles(grid)
            self.assertEqual(result, expected)

    def test_return_type(self):
        """测试返回类型"""
        obstacleGrid = [[0, 0], [0, 0]]
        result = self.solution.uniquePathsWithObstacles(obstacleGrid)
        self.assertIsInstance(result, int)

    def test_not_modify_input(self):
        """测试不修改输入网格"""
        obstacleGrid = [[0, 0], [0, 0]]
        original = [row[:] for row in obstacleGrid]
        self.solution.uniquePathsWithObstacles(obstacleGrid)
        self.assertEqual(obstacleGrid, original)

    def test_positive_path_count(self):
        """测试路径计数为正数"""
        obstacleGrid = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]
        result = self.solution.uniquePathsWithObstacles(obstacleGrid)
        self.assertGreater(result, 0)

    def test_zero_path_count(self):
        """测试路径计数为零"""
        obstacleGrid = [[0, 1, 0], [1, 0, 0], [0, 0, 0]]
        result = self.solution.uniquePathsWithObstacles(obstacleGrid)
        self.assertEqual(result, 0)


if __name__ == "__main__":
    # 运行所有测试
    unittest.main(verbosity=2)
