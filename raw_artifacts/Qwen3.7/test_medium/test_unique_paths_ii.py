import unittest


class Solution(object):
    def uniquePathsWithObstacles(self, obstacleGrid):
        """
        :type obstacleGrid: List[List[int]]
        :rtype: int
        """
        m, n = len(obstacleGrid), len(obstacleGrid[0])
        dp = [[0 for _ in range(n)] for _ in range(m)]

        if obstacleGrid[0][0] == 1 or obstacleGrid[m-1][n-1] == 1:
            return 0

        dp[0][0] = 1
        for index in range(1, m):
            if obstacleGrid[index][0] == 1:
                dp[index][0] = 0
            else:
                dp[index][0] = dp[index-1][0]

        for index in range(1, n):
            if obstacleGrid[0][index] == 1:
                dp[0][index] = 0
            else:
                dp[0][index] = dp[0][index-1]

        for index_i in range(1, m):
            for index_j in range(1, n):
                if obstacleGrid[index_i][index_j] == 1:
                    dp[index_i][index_j] = 0
                else:
                    dp[index_i][index_j] = dp[index_i-1][index_j] + dp[index_i][index_j-1]

        return dp[m-1][n-1]


class TestUniquePathsWithObstacles(unittest.TestCase):

    def setUp(self):
        """在每个测试方法执行前创建 Solution 实例"""
        self.solution = Solution()

    def assertUniquePaths(self, obstacleGrid, expected):
        """辅助方法：验证 uniquePathsWithObstacles 结果"""
        result = self.solution.uniquePathsWithObstacles(obstacleGrid)
        self.assertEqual(result, expected,
                        f"Input: obstacleGrid={obstacleGrid}\n"
                        f"Expected: {expected}\n"
                        f"Got: {result}")

    def test_example_1(self):
        """测试示例1：3x3网格，中间有障碍"""
        obstacleGrid = [[0, 0, 0],
                       [0, 1, 0],
                       [0, 0, 0]]
        expected = 2
        self.assertUniquePaths(obstacleGrid, expected)

    def test_example_2(self):
        """测试示例2：2x2网格，右上角有障碍"""
        obstacleGrid = [[0, 1],
                       [0, 0]]
        expected = 1
        self.assertUniquePaths(obstacleGrid, expected)

    def test_no_obstacles(self):
        """测试无障碍物的网格（纯路径计数）"""
        # 3x3 无障碍，路径数 = C(4,2) = 6
        obstacleGrid = [[0, 0, 0],
                       [0, 0, 0],
                       [0, 0, 0]]
        expected = 6
        self.assertUniquePaths(obstacleGrid, expected)

    def test_start_is_obstacle(self):
        """测试起点是障碍物（无路径）"""
        obstacleGrid = [[1, 0],
                       [0, 0]]
        expected = 0
        self.assertUniquePaths(obstacleGrid, expected)

    def test_end_is_obstacle(self):
        """测试终点是障碍物（无路径）"""
        obstacleGrid = [[0, 0],
                       [0, 1]]
        expected = 0
        self.assertUniquePaths(obstacleGrid, expected)

    def test_both_start_and_end_obstacle(self):
        """测试起点和终点都是障碍物"""
        obstacleGrid = [[1, 0],
                       [0, 1]]
        expected = 0
        self.assertUniquePaths(obstacleGrid, expected)

    def test_1x1_no_obstacle(self):
        """测试1x1网格，无障碍"""
        obstacleGrid = [[0]]
        expected = 1
        self.assertUniquePaths(obstacleGrid, expected)

    def test_1x1_with_obstacle(self):
        """测试1x1网格，有障碍"""
        obstacleGrid = [[1]]
        expected = 0
        self.assertUniquePaths(obstacleGrid, expected)

    def test_1xn_all_clear(self):
        """测试1xn网格，全通"""
        obstacleGrid = [[0, 0, 0, 0, 0]]
        expected = 1
        self.assertUniquePaths(obstacleGrid, expected)

    def test_1xn_with_obstacle(self):
        """测试1xn网格，中间有障碍"""
        obstacleGrid = [[0, 0, 1, 0, 0]]
        expected = 0
        self.assertUniquePaths(obstacleGrid, expected)

    def test_mx1_all_clear(self):
        """测试mx1网格，全通"""
        obstacleGrid = [[0], [0], [0], [0]]
        expected = 1
        self.assertUniquePaths(obstacleGrid, expected)

    def test_mx1_with_obstacle(self):
        """测试mx1网格，中间有障碍"""
        obstacleGrid = [[0], [0], [1], [0]]
        expected = 0
        self.assertUniquePaths(obstacleGrid, expected)

    def test_obstacle_blocks_all_paths(self):
        """测试障碍物完全阻断所有路径"""
        obstacleGrid = [[0, 0, 0],
                       [1, 1, 0],
                       [0, 0, 0]]
        # 第二行前两个都是障碍，无法到达右下角
        expected = 1  # 只能走：右->右->下->下
        self.assertUniquePaths(obstacleGrid, expected)

    def test_multiple_obstacles(self):
        """测试多个障碍物"""
        obstacleGrid = [[0, 0, 0, 0],
                       [0, 1, 0, 0],
                       [0, 0, 1, 0],
                       [0, 0, 0, 0]]
        # 两个障碍物分散，仍有多种路径
        expected = 4
        self.assertUniquePaths(obstacleGrid, expected)

    def test_obstacle_on_first_row(self):
        """测试第一行有障碍物"""
        obstacleGrid = [[0, 1, 0, 0],
                       [0, 0, 0, 0],
                       [0, 0, 0, 0]]
        # 第一行的障碍会阻断该行右侧所有格子，但可以从下方绕行
        expected = 3
        self.assertUniquePaths(obstacleGrid, expected)

    def test_obstacle_on_first_col(self):
        """测试第一列有障碍物"""
        obstacleGrid = [[0, 0, 0],
                       [1, 0, 0],
                       [0, 0, 0]]
        # 第一列的障碍会阻断该列下方所有格子，但可以从右侧绕行
        expected = 2
        self.assertUniquePaths(obstacleGrid, expected)

    def test_large_grid_no_obstacles(self):
        """测试较大网格无障碍"""
        # 4x5 网格无障碍，路径数 = C(7,3) = 35
        obstacleGrid = [[0 for _ in range(5)] for _ in range(4)]
        expected = 35
        self.assertUniquePaths(obstacleGrid, expected)

    def test_all_obstacles_except_start_end(self):
        """测试除了起点终点外全是障碍物"""
        obstacleGrid = [[0, 1, 1],
                       [1, 1, 1],
                       [1, 1, 0]]
        expected = 0
        self.assertUniquePaths(obstacleGrid, expected)

    def test_diagonal_obstacles(self):
        """测试对角线障碍物"""
        obstacleGrid = [[0, 1, 0],
                       [1, 0, 1],
                       [0, 1, 0]]
        expected = 0
        self.assertUniquePaths(obstacleGrid, expected)

    def test_result_type_and_range(self):
        """测试返回值类型和范围"""
        obstacleGrid = [[0, 0], [0, 0]]
        result = self.solution.uniquePathsWithObstacles(obstacleGrid)
        self.assertIsInstance(result, int)
        self.assertLessEqual(result, 2 * 10**9)


def print_grid(grid, label=""):
    """辅助函数：格式化打印网格"""
    print(f"{label}")
    for row in grid:
        print("  " + str(row))


def run_manual_demo():
    """手动演示运行效果"""
    print("=" * 60)
    print("Unique Paths with Obstacles (有障碍物的唯一路径) 测试演示")
    print("=" * 60)

    solution = Solution()

    test_cases = [
        [[0, 0, 0], [0, 1, 0], [0, 0, 0]],
        [[0, 1], [0, 0]],
        [[0, 0, 0], [0, 0, 0], [0, 0, 0]],
        [[0, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 0]],
    ]

    for grid in test_cases:
        print_grid(grid, "网格 (0=空地, 1=障碍):")
        result = solution.uniquePathsWithObstacles(grid)
        print(f"唯一路径数量: {result}")
        print("-" * 40)


if __name__ == "__main__":
    # 先运行演示
    run_manual_demo()

    # 再运行单元测试
    print("\n运行单元测试...")
    print("=" * 60)
    unittest.main(verbosity=2)