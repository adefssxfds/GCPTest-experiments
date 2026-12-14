import unittest


class Solution(object):
    def largestRectangleArea(self, heights):
        if not heights:
            return 0

        stack = []
        result, index = 0, 0

        while index < len(heights):
            if not stack or heights[index] >= heights[stack[-1]]:
                stack.append(index)
                index += 1
            else:
                curr = stack.pop()
                if not stack:
                    area = heights[curr] * index
                else:
                    area = heights[curr] * (index - stack[-1] - 1)
                result = max(result, area)

        while stack:
            curr = stack.pop()
            if not stack:
                area = heights[curr] * index
            else:
                area = heights[curr] * (index - stack[-1] - 1)
            result = max(result, area)
        return result

    def maximalRectangle(self, matrix):
        if not matrix:
            return 0
        m, n = len(matrix), len(matrix[0])
        heights = [0 for index in range(n)]
        result = 0

        for index_i in range(m):
            for index_j in range(n):
                if matrix[index_i][index_j] != "0":
                    heights[index_j] = heights[index_j] + 1
                else:
                    heights[index_j] = 0

            result = max(result, self.largestRectangleArea(heights))
        return result


class TestMaximalRectangle(unittest.TestCase):
    def test_example1(self):
        """测试LeetCode官方示例1"""
        solution = Solution()
        matrix = [
            ["1", "0", "1", "0", "0"],
            ["1", "0", "1", "1", "1"],
            ["1", "1", "1", "1", "1"],
            ["1", "0", "0", "1", "0"],
        ]
        expected = 6
        self.assertEqual(solution.maximalRectangle(matrix), expected)

    def test_example2(self):
        """测试LeetCode官方示例2：空矩阵"""
        solution = Solution()
        matrix = []
        expected = 0
        self.assertEqual(solution.maximalRectangle(matrix), expected)

    def test_example3(self):
        """测试LeetCode官方示例3：单个'0'"""
        solution = Solution()
        matrix = [["0"]]
        expected = 0
        self.assertEqual(solution.maximalRectangle(matrix), expected)

    def test_example4(self):
        """测试LeetCode官方示例4：单个'1'"""
        solution = Solution()
        matrix = [["1"]]
        expected = 1
        self.assertEqual(solution.maximalRectangle(matrix), expected)

    def test_all_ones(self):
        """测试全1矩阵"""
        solution = Solution()
        matrix = [["1", "1", "1"], ["1", "1", "1"], ["1", "1", "1"]]
        expected = 9
        self.assertEqual(solution.maximalRectangle(matrix), expected)

    def test_all_zeros(self):
        """测试全0矩阵"""
        solution = Solution()
        matrix = [["0", "0", "0"], ["0", "0", "0"], ["0", "0", "0"]]
        expected = 0
        self.assertEqual(solution.maximalRectangle(matrix), expected)

    def test_single_row_all_ones(self):
        """测试单行全1"""
        solution = Solution()
        matrix = [["1", "1", "1", "1", "1"]]
        expected = 5
        self.assertEqual(solution.maximalRectangle(matrix), expected)

    def test_single_row_mixed(self):
        """测试单行混合"""
        solution = Solution()
        matrix = [["1", "0", "1", "1", "1"]]
        expected = 3
        self.assertEqual(solution.maximalRectangle(matrix), expected)

    def test_single_column_all_ones(self):
        """测试单列全1"""
        solution = Solution()
        matrix = [["1"], ["1"], ["1"], ["1"], ["1"]]
        expected = 5
        self.assertEqual(solution.maximalRectangle(matrix), expected)

    def test_single_column_mixed(self):
        """测试单列混合"""
        solution = Solution()
        matrix = [["1"], ["0"], ["1"], ["1"], ["1"]]
        expected = 3
        self.assertEqual(solution.maximalRectangle(matrix), expected)

    def test_2x2_all_ones(self):
        """测试2x2全1矩阵"""
        solution = Solution()
        matrix = [["1", "1"], ["1", "1"]]
        expected = 4
        self.assertEqual(solution.maximalRectangle(matrix), expected)

    def test_2x2_with_zeros(self):
        """测试2x2带零的矩阵"""
        solution = Solution()
        matrix = [["1", "0"], ["1", "1"]]
        expected = 2
        self.assertEqual(solution.maximalRectangle(matrix), expected)

    def test_3x3_with_max_rectangle(self):
        """测试3x3矩阵，最大矩形在中间"""
        solution = Solution()
        matrix = [["1", "1", "1"], ["1", "0", "1"], ["1", "1", "1"]]
        expected = 3  # 任何一行或一列的连续1
        self.assertEqual(solution.maximalRectangle(matrix), expected)

    def test_large_rectangle_with_border_zeros(self):
        """测试大矩形被零包围"""
        solution = Solution()
        matrix = [
            ["0", "0", "0", "0", "0"],
            ["0", "1", "1", "1", "0"],
            ["0", "1", "1", "1", "0"],
            ["0", "1", "1", "1", "0"],
            ["0", "0", "0", "0", "0"],
        ]
        expected = 9
        self.assertEqual(solution.maximalRectangle(matrix), expected)

    def test_complex_shape(self):
        """测试复杂形状"""
        solution = Solution()
        matrix = [
            ["1", "1", "0", "1"],
            ["1", "1", "1", "1"],
            ["1", "1", "1", "1"],
            ["1", "1", "0", "1"],
        ]
        expected = 8  # 中间2x4或4x2区域
        self.assertEqual(solution.maximalRectangle(matrix), expected)

    def test_vertical_rectangle(self):
        """测试垂直矩形"""
        solution = Solution()
        matrix = [["1", "0", "0"], ["1", "1", "0"], ["1", "1", "0"], ["1", "0", "0"]]
        expected = 4  # 第一列的4个1或者中间列的2个1
        self.assertEqual(solution.maximalRectangle(matrix), expected)

    def test_horizontal_rectangle(self):
        """测试水平矩形"""
        solution = Solution()
        matrix = [["1", "1", "1", "1"], ["0", "0", "1", "1"], ["0", "0", "0", "0"]]
        expected = 4  # 第一行的4个1
        self.assertEqual(solution.maximalRectangle(matrix), expected)

    def test_large_matrix(self):
        """测试大矩阵"""
        solution = Solution()
        # 创建一个10x10的矩阵，中间有5x5的全1区域
        matrix = [["0"] * 10 for _ in range(10)]
        for i in range(3, 8):
            for j in range(3, 8):
                matrix[i][j] = "1"
        expected = 25
        self.assertEqual(solution.maximalRectangle(matrix), expected)

    def test_all_ones_large(self):
        """测试大型全1矩阵"""
        solution = Solution()
        rows, cols = 50, 50
        matrix = [["1"] * cols for _ in range(rows)]
        expected = rows * cols
        self.assertEqual(solution.maximalRectangle(matrix), expected)

    def test_alternating_pattern(self):
        """测试交替模式"""
        solution = Solution()
        matrix = [
            ["1", "0", "1", "0"],
            ["1", "0", "1", "0"],
            ["1", "0", "1", "0"],
            ["1", "0", "1", "0"],
        ]
        expected = 4  # 任何一列的4个1
        self.assertEqual(solution.maximalRectangle(matrix), expected)

    def test_checkerboard_pattern(self):
        """测试棋盘模式"""
        solution = Solution()
        matrix = [["1", "0", "1"], ["0", "1", "0"], ["1", "0", "1"]]
        expected = 1  # 没有相邻的1
        self.assertEqual(solution.maximalRectangle(matrix), expected)

    def test_edge_case_two_rows(self):
        """测试两行的情况"""
        solution = Solution()
        matrix = [["1", "1", "1"], ["1", "1", "1"]]
        expected = 6
        self.assertEqual(solution.maximalRectangle(matrix), expected)

    def test_edge_case_two_cols(self):
        """测试两列的情况"""
        solution = Solution()
        matrix = [["1", "1"], ["1", "1"], ["1", "1"]]
        expected = 6
        self.assertEqual(solution.maximalRectangle(matrix), expected)

    def test_non_rectangular_shape(self):
        """测试非矩形形状"""
        solution = Solution()
        matrix = [
            ["1", "1", "1", "1", "1"],
            ["1", "1", "1", "1", "0"],
            ["1", "1", "1", "0", "0"],
            ["1", "1", "0", "0", "0"],
            ["1", "0", "0", "0", "0"],
        ]
        expected = 9  # 左上角的3x3区域
        self.assertEqual(solution.maximalRectangle(matrix), expected)


if __name__ == "__main__":
    unittest.main()
