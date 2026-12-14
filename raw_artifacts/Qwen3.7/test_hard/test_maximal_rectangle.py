import unittest


# 将你的源代码类放在这里（或者通过 import 引入）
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
    def setUp(self):
        self.solution = Solution()

    def test_example_1(self):
        """测试示例 1: 经典的 4x5 矩阵"""
        matrix = [
            ["1", "0", "1", "0", "0"],
            ["1", "0", "1", "1", "1"],
            ["1", "1", "1", "1", "1"],
            ["1", "0", "0", "1", "0"],
        ]
        # 最大矩形位于中间偏右，面积为 6
        expected = 6
        self.assertEqual(self.solution.maximalRectangle(matrix), expected)

    def test_empty_matrix(self):
        """边界测试: 空矩阵"""
        matrix = []
        expected = 0
        self.assertEqual(self.solution.maximalRectangle(matrix), expected)

    def test_single_element_one(self):
        """边界测试: 只有一个元素且为 '1'"""
        matrix = [["1"]]
        expected = 1
        self.assertEqual(self.solution.maximalRectangle(matrix), expected)

    def test_single_element_zero(self):
        """边界测试: 只有一个元素且为 '0'"""
        matrix = [["0"]]
        expected = 0
        self.assertEqual(self.solution.maximalRectangle(matrix), expected)

    def test_all_zeros(self):
        """测试: 全为 '0' 的矩阵"""
        matrix = [["0", "0"], ["0", "0"]]
        expected = 0
        self.assertEqual(self.solution.maximalRectangle(matrix), expected)

    def test_all_ones(self):
        """测试: 全为 '1' 的矩阵"""
        matrix = [["1", "1", "1"], ["1", "1", "1"]]
        expected = 6  # 2 * 3
        self.assertEqual(self.solution.maximalRectangle(matrix), expected)

    def test_single_row(self):
        """测试: 单行矩阵"""
        matrix = [["1", "0", "1", "1", "1"]]
        expected = 3  # 连续的三个 1
        self.assertEqual(self.solution.maximalRectangle(matrix), expected)

    def test_single_column(self):
        """测试: 单列矩阵"""
        matrix = [["1"], ["1"], ["0"], ["1"]]
        expected = 2  # 顶部两个连续的 1
        self.assertEqual(self.solution.maximalRectangle(matrix), expected)

    def test_large_rectangle(self):
        """测试: 存在大面积矩形"""
        matrix = [
            ["1", "1", "1", "1"],
            ["1", "1", "1", "1"],
            ["1", "1", "1", "1"],
            ["0", "0", "0", "0"],
        ]
        expected = 12  # 3 * 4
        self.assertEqual(self.solution.maximalRectangle(matrix), expected)

    def test_largest_rectangle_area_standalone(self):
        """单独测试直方图最大面积算法"""
        heights = [2, 1, 5, 6, 2, 3]
        expected = 10  # 5 * 2 (对应高度5和6的区间)
        self.assertEqual(self.solution.largestRectangleArea(heights), expected)


if __name__ == "__main__":
    unittest.main()
