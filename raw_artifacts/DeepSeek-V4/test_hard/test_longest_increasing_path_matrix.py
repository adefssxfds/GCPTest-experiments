import unittest


class Solution(object):
    def longestIncreasingPath(self, matrix):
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
    def test_example1(self):
        """测试示例1：3x3矩阵"""
        solution = Solution()
        matrix = [[9, 9, 4], [6, 6, 8], [2, 1, 1]]
        expected = 4
        self.assertEqual(solution.longestIncreasingPath(matrix), expected)

    def test_example2(self):
        """测试示例2：3x3矩阵"""
        solution = Solution()
        matrix = [[3, 4, 5], [3, 2, 6], [2, 2, 1]]
        expected = 4
        self.assertEqual(solution.longestIncreasingPath(matrix), expected)

    def test_single_element(self):
        """测试单元素矩阵"""
        solution = Solution()
        matrix = [[1]]
        expected = 1
        self.assertEqual(solution.longestIncreasingPath(matrix), expected)

    def test_single_row_increasing(self):
        """测试单行递增矩阵"""
        solution = Solution()
        matrix = [[1, 2, 3, 4, 5]]
        expected = 5
        self.assertEqual(solution.longestIncreasingPath(matrix), expected)

    def test_single_row_decreasing(self):
        """测试单行递减矩阵"""
        solution = Solution()
        matrix = [[5, 4, 3, 2, 1]]
        expected = 1  # 只能从大到小，所以最长路径为1
        self.assertEqual(solution.longestIncreasingPath(matrix), expected)

    def test_single_column_increasing(self):
        """测试单列递增矩阵"""
        solution = Solution()
        matrix = [[1], [2], [3], [4], [5]]
        expected = 5
        self.assertEqual(solution.longestIncreasingPath(matrix), expected)

    def test_all_equal(self):
        """测试所有元素相等"""
        solution = Solution()
        matrix = [[1, 1, 1], [1, 1, 1], [1, 1, 1]]
        expected = 1
        self.assertEqual(solution.longestIncreasingPath(matrix), expected)

    def test_spiral_pattern(self):
        """测试螺旋递增模式"""
        solution = Solution()
        matrix = [[1, 2, 3], [8, 9, 4], [7, 6, 5]]
        expected = 9  # 可以从1到9
        self.assertEqual(solution.longestIncreasingPath(matrix), expected)

    def test_negative_numbers(self):
        """测试包含负数"""
        solution = Solution()
        matrix = [[-1, 0, 1], [-2, -3, 2], [-5, -4, 3]]
        expected = 7  # -5 -> -4 -> -3 -> -2 -> -1 -> 0 -> 1 -> 2 -> 3
        self.assertEqual(solution.longestIncreasingPath(matrix), expected)

    def test_zero_values(self):
        """测试包含0值"""
        solution = Solution()
        matrix = [[0, 1, 2], [3, 4, 5], [6, 7, 8]]
        expected = 9
        self.assertEqual(solution.longestIncreasingPath(matrix), expected)

    def test_2x2_matrix(self):
        """测试2x2矩阵"""
        solution = Solution()
        matrix = [[1, 2], [3, 4]]
        expected = 4  # 可以从1->2->4 或 1->3->4
        self.assertEqual(solution.longestIncreasingPath(matrix), expected)

    def test_2x2_zigzag(self):
        """测试2x2之字形矩阵"""
        solution = Solution()
        matrix = [[1, 3], [2, 4]]
        expected = 3  # 1->3->4 或 1->2->4
        self.assertEqual(solution.longestIncreasingPath(matrix), expected)

    def test_3x2_matrix(self):
        """测试3x2矩阵"""
        solution = Solution()
        matrix = [[1, 2], [3, 4], [5, 6]]
        expected = 6
        self.assertEqual(solution.longestIncreasingPath(matrix), expected)

    def test_2x3_matrix(self):
        """测试2x3矩阵"""
        solution = Solution()
        matrix = [[1, 2, 3], [6, 5, 4]]
        expected = 6  # 从1开始，可以蛇形走完
        self.assertEqual(solution.longestIncreasingPath(matrix), expected)

    def test_large_matrix(self):
        """测试大矩阵（性能测试）"""
        solution = Solution()
        matrix = [[i + j for j in range(100)] for i in range(100)]
        # 这个矩阵中最长路径应该是200（从左上角到右下角）
        expected = 199  # 实际上从0到198需要199步
        self.assertEqual(solution.longestIncreasingPath(matrix), expected)

    def test_disconnected_paths(self):
        """测试多个独立路径"""
        solution = Solution()
        matrix = [[1, 9, 10], [2, 8, 7], [3, 6, 5]]
        expected = 9  # 可以走1->2->3->6->5 或 1->2->3->6->7->8->9
        self.assertEqual(solution.longestIncreasingPath(matrix), expected)


if __name__ == "__main__":
    unittest.main()
