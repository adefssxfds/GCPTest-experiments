import unittest


# 将你的源代码类放在这里（或者通过 import 引入）
class Solution(object):
    def longestIncreasingPath(self, matrix):
        if not matrix or not matrix[0]:
            return 0
        result = 0
        dp = [[0 for col in range(len(matrix[0]))] for row in range(len(matrix))]
        for row in range(len(matrix)):
            for col in range(len(matrix[0])):
                result = max(result, self.dfs(matrix, dp, row, col))

        return result

    def dfs(self, matrix, dp, i, j):
        if dp[i][j]:
            return dp[i][j]
        max_depth = 0
        direction = [[0, 1], [0, -1], [1, 0], [-1, 0]]
        for d in direction:
            x, y = i + d[0], j + d[1]
            if (
                0 <= x < len(matrix)
                and 0 <= y < len(matrix[0])
                and matrix[x][y] < matrix[i][j]
            ):
                max_depth = max(max_depth, self.dfs(matrix, dp, x, y))

        dp[i][j] = max_depth + 1
        return dp[i][j]


class TestLongestIncreasingPath(unittest.TestCase):
    def setUp(self):
        self.solution = Solution()

    def test_example_1(self):
        """测试示例 1: 经典递增路径"""
        matrix = [[9, 9, 4], [6, 6, 8], [2, 1, 1]]
        # 最长路径之一: 1 -> 2 -> 6 -> 9 或 1 -> 2 -> 8 -> 9，长度为 4
        expected = 4
        self.assertEqual(self.solution.longestIncreasingPath(matrix), expected)

    def test_example_2(self):
        """测试示例 2: 对角线递增"""
        matrix = [[3, 4, 5], [3, 2, 6], [2, 2, 1]]
        # 最长路径: 1 -> 2 -> 3 -> 4 -> 5 或 1 -> 2 -> 3 -> 4 -> 6，长度为 5
        expected = 5
        self.assertEqual(self.solution.longestIncreasingPath(matrix), expected)

    def test_empty_matrix(self):
        """边界测试: 空矩阵"""
        matrix = []
        expected = 0
        self.assertEqual(self.solution.longestIncreasingPath(matrix), expected)

    def test_single_element(self):
        """边界测试: 只有一个元素"""
        matrix = [[7]]
        expected = 1
        self.assertEqual(self.solution.longestIncreasingPath(matrix), expected)

    def test_single_row(self):
        """边界测试: 单行矩阵"""
        matrix = [[1, 2, 3, 4, 5]]
        expected = 5
        self.assertEqual(self.solution.longestIncreasingPath(matrix), expected)

    def test_single_column(self):
        """边界测试: 单列矩阵"""
        matrix = [[5], [4], [3], [2], [1]]
        # 注意：路径必须是严格递增的，这里只能从下往上走 1->2->3->4->5
        expected = 5
        self.assertEqual(self.solution.longestIncreasingPath(matrix), expected)

    def test_all_same_elements(self):
        """测试: 矩阵中所有元素相同（无法递增）"""
        matrix = [[1, 1, 1], [1, 1, 1]]
        expected = 1
        self.assertEqual(self.solution.longestIncreasingPath(matrix), expected)

    def test_descending_matrix(self):
        """测试: 完全降序矩阵（从左上到右下递减）"""
        matrix = [[5, 4, 3], [4, 3, 2], [3, 2, 1]]
        expected = 5  # 1 -> 2 -> 3 -> 4 -> 5
        self.assertEqual(self.solution.longestIncreasingPath(matrix), expected)


if __name__ == "__main__":
    unittest.main()
