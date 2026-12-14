import unittest
from typing import List


class Solution(object):
    def minPathSum(self, grid):
        """
        :type grid: List[List[int]]
        :rtype: int
        """
        if not grid:
            return 0

        row, col = len(grid), len(grid[0])
        dp = [[0 for _ in range(col)] for _ in range(row)]
        dp[0][0] = grid[0][0]

        for index in range(1, row):
            dp[index][0] = dp[index-1][0] + grid[index][0]

        for index in range(1, col):
            dp[0][index] = dp[0][index-1] + grid[0][index]

        for index_i in range(1, row):
            for index_j in range(1, col):
                dp[index_i][index_j] = min(dp[index_i-1][index_j], dp[index_i][index_j-1]) + grid[index_i][index_j]

        return dp[row-1][col-1]


class TestMinPathSum(unittest.TestCase):

    def setUp(self):
        """在每个测试方法执行前创建 Solution 实例"""
        self.solution = Solution()

    def test_example_1(self):
        """测试示例1: 3x3网格"""
        grid = [[1, 3, 1], [1, 5, 1], [4, 2, 1]]
        expected = 7
        result = self.solution.minPathSum(grid)
        self.assertEqual(result, expected, f"Expected {expected}, got {result}")

    def test_example_2(self):
        """测试示例2: 2x3网格"""
        grid = [[1, 2, 3], [4, 5, 6]]
        expected = 12
        result = self.solution.minPathSum(grid)
        self.assertEqual(result, expected, f"Expected {expected}, got {result}")

    def test_single_cell(self):
        """测试单格网格: 1x1"""
        grid = [[5]]
        expected = 5
        result = self.solution.minPathSum(grid)
        self.assertEqual(result, expected, f"Expected {expected}, got {result}")

    def test_single_row(self):
        """测试单行网格: 1xn"""
        grid = [[1, 2, 3, 4, 5]]
        expected = 15  # 只能往右走: 1+2+3+4+5
        result = self.solution.minPathSum(grid)
        self.assertEqual(result, expected, f"Expected {expected}, got {result}")

    def test_single_column(self):
        """测试单列网格: mx1"""
        grid = [[1], [2], [3], [4]]
        expected = 10  # 只能往下走: 1+2+3+4
        result = self.solution.minPathSum(grid)
        self.assertEqual(result, expected, f"Expected {expected}, got {result}")

    def test_all_zeros(self):
        """测试全零网格"""
        grid = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]
        expected = 0
        result = self.solution.minPathSum(grid)
        self.assertEqual(result, expected, f"Expected {expected}, got {result}")

    def test_minimum_values(self):
        """测试最小值边界: 所有元素为0"""
        grid = [[0]]
        expected = 0
        result = self.solution.minPathSum(grid)
        self.assertEqual(result, expected, f"Expected {expected}, got {result}")

    def test_maximum_values(self):
        """测试最大值边界: 元素接近200"""
        grid = [[200, 200], [200, 200]]
        expected = 600  # 200 + 200 + 200 (任意路径都是3个格子)
        result = self.solution.minPathSum(grid)
        self.assertEqual(result, expected, f"Expected {expected}, got {result}")

    def test_optimal_path_goes_right_then_down(self):
        """测试最优路径先往右再往下的情况"""
        grid = [
            [1, 1, 1],
            [100, 100, 1],
            [100, 100, 1]
        ]
        # 最优路径: 1->1->1->1->1 = 5 (先往右到底，再往下)
        expected = 5
        result = self.solution.minPathSum(grid)
        self.assertEqual(result, expected, f"Expected {expected}, got {result}")

    def test_optimal_path_goes_down_then_right(self):
        """测试最优路径先往下再往右的情况"""
        grid = [
            [1, 100, 100],
            [1, 100, 100],
            [1, 1, 1]
        ]
        # 最优路径: 1->1->1->1->1 = 5 (先往下到底，再往右)
        expected = 5
        result = self.solution.minPathSum(grid)
        self.assertEqual(result, expected, f"Expected {expected}, got {result}")

    def test_complex_grid(self):
        """测试较复杂的网格"""
        grid = [
            [1, 3, 1, 2],
            [1, 5, 1, 3],
            [4, 2, 1, 1],
            [2, 1, 3, 1]
        ]
        # 手动验证最优路径: 1->3->1->1->1->1->1 = 9
        # 路径: (0,0)->(0,1)->(0,2)->(1,2)->(2,2)->(2,3)->(3,3)
        expected = 9
        result = self.solution.minPathSum(grid)
        self.assertEqual(result, expected, f"Expected {expected}, got {result}")

    def test_empty_grid(self):
        """测试空网格（边界情况）"""
        grid = []
        expected = 0
        result = self.solution.minPathSum(grid)
        self.assertEqual(result, expected, f"Expected {expected}, got {result}")


def run_manual_demo():
    """手动演示运行效果"""
    print("=" * 50)
    print("MinPathSum 测试演示")
    print("=" * 50)

    solution = Solution()

    test_cases = [
        ([[1, 3, 1], [1, 5, 1], [4, 2, 1]], 7),
        ([[1, 2, 3], [4, 5, 6]], 12),
        ([[5]], 5),
        ([[1, 2, 3, 4, 5]], 15),
        ([[1], [2], [3], [4]], 10),
    ]

    for i, (grid, expected) in enumerate(test_cases, 1):
        result = solution.minPathSum(grid)
        status = "✅ PASS" if result == expected else "❌ FAIL"
        print(f"测试用例 {i}: {status}")
        print(f"  网格: {grid}")
        print(f"  期望: {expected}, 实际: {result}")
        print()


if __name__ == "__main__":
    # 先运行演示
    run_manual_demo()

    # 再运行单元测试
    print("=" * 50)
    print("运行单元测试...")
    print("=" * 50)
    unittest.main(verbosity=2)