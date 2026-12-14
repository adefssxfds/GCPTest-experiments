import unittest
from typing import List


class Solution(object):
    def spiralOrder(self, matrix):
        if not matrix:
            return []

        R, C = len(matrix), len(matrix[0])
        dr = [0, 1, 0, -1]
        dc = [1, 0, -1, 0]

        result = []
        seen = [[False] * C for _ in range(R)]
        row = 0
        col = 0
        di = 0
        for _ in range(R * C):
            result.append(matrix[row][col])
            seen[row][col] = True
            rr, cc = row + dr[di], col + dc[di]
            if 0 <= rr < R and 0 <= cc < C and not seen[rr][cc]:
                row, col = rr, cc
            else:
                di = (di + 1) % 4
                row, col = row + dr[di], col + dc[di]

        return result


class TestSpiralOrder(unittest.TestCase):
    """测试螺旋矩阵功能"""

    def setUp(self):
        """初始化测试对象"""
        self.solution = Solution()

    def test_example_1(self):
        """测试示例1: 3x3矩阵"""
        matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
        expected = [1, 2, 3, 6, 9, 8, 7, 4, 5]
        self.assertEqual(self.solution.spiralOrder(matrix), expected)

    def test_example_2(self):
        """测试示例2: 3x4矩阵"""
        matrix = [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]]
        expected = [1, 2, 3, 4, 8, 12, 11, 10, 9, 5, 6, 7]
        self.assertEqual(self.solution.spiralOrder(matrix), expected)

    def test_empty_matrix(self):
        """测试空矩阵"""
        matrix = []
        expected = []
        self.assertEqual(self.solution.spiralOrder(matrix), expected)

    def test_1x1_matrix(self):
        """测试1x1矩阵"""
        matrix = [[1]]
        expected = [1]
        self.assertEqual(self.solution.spiralOrder(matrix), expected)

        matrix = [[-5]]
        expected = [-5]
        self.assertEqual(self.solution.spiralOrder(matrix), expected)

    def test_1xN_matrix(self):
        """测试单行矩阵"""
        test_cases = [
            ([[1, 2, 3]], [1, 2, 3]),
            ([[1, 2, 3, 4, 5]], [1, 2, 3, 4, 5]),
            ([[1]], [1]),
            ([[-1, -2, -3]], [-1, -2, -3]),
        ]

        for matrix, expected in test_cases:
            with self.subTest(matrix=matrix):
                self.assertEqual(self.solution.spiralOrder(matrix), expected)

    def test_Nx1_matrix(self):
        """测试单列矩阵"""
        test_cases = [
            ([[1], [2], [3]], [1, 2, 3]),
            ([[1], [2], [3], [4], [5]], [1, 2, 3, 4, 5]),
            ([[1]], [1]),
            ([[-1], [-2], [-3]], [-1, -2, -3]),
        ]

        for matrix, expected in test_cases:
            with self.subTest(matrix=matrix):
                self.assertEqual(self.solution.spiralOrder(matrix), expected)

    def test_2x2_matrix(self):
        """测试2x2矩阵"""
        matrix = [[1, 2], [3, 4]]
        expected = [1, 2, 4, 3]
        self.assertEqual(self.solution.spiralOrder(matrix), expected)

        matrix = [[1, 2], [3, 4], [5, 6]]
        expected = [1, 2, 4, 6, 5, 3]
        self.assertEqual(self.solution.spiralOrder(matrix), expected)

    def test_2x3_matrix(self):
        """测试2x3矩阵"""
        matrix = [[1, 2, 3], [4, 5, 6]]
        expected = [1, 2, 3, 6, 5, 4]
        self.assertEqual(self.solution.spiralOrder(matrix), expected)

    def test_3x2_matrix(self):
        """测试3x2矩阵"""
        matrix = [[1, 2], [3, 4], [5, 6]]
        expected = [1, 2, 4, 6, 5, 3]
        self.assertEqual(self.solution.spiralOrder(matrix), expected)

    def test_3x3_matrix(self):
        """测试3x3矩阵"""
        test_cases = [
            ([[1, 2, 3], [4, 5, 6], [7, 8, 9]], [1, 2, 3, 6, 9, 8, 7, 4, 5]),
            ([[1, 1, 1], [2, 2, 2], [3, 3, 3]], [1, 1, 1, 2, 3, 3, 3, 2, 2]),
            (
                [[-1, -2, -3], [-4, -5, -6], [-7, -8, -9]],
                [-1, -2, -3, -6, -9, -8, -7, -4, -5],
            ),
        ]

        for matrix, expected in test_cases:
            with self.subTest(matrix=matrix):
                self.assertEqual(self.solution.spiralOrder(matrix), expected)

    def test_3x4_matrix(self):
        """测试3x4矩阵"""
        matrix = [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]]
        expected = [1, 2, 3, 4, 8, 12, 11, 10, 9, 5, 6, 7]
        self.assertEqual(self.solution.spiralOrder(matrix), expected)

    def test_4x3_matrix(self):
        """测试4x3矩阵"""
        matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9], [10, 11, 12]]
        expected = [1, 2, 3, 6, 9, 12, 11, 10, 7, 4, 5, 8]
        self.assertEqual(self.solution.spiralOrder(matrix), expected)

    def test_4x4_matrix(self):
        """测试4x4矩阵"""
        matrix = [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12], [13, 14, 15, 16]]
        expected = [1, 2, 3, 4, 8, 12, 16, 15, 14, 13, 9, 5, 6, 7, 11, 10]
        self.assertEqual(self.solution.spiralOrder(matrix), expected)

    def test_5x5_matrix(self):
        """测试5x5矩阵"""
        matrix = [
            [1, 2, 3, 4, 5],
            [6, 7, 8, 9, 10],
            [11, 12, 13, 14, 15],
            [16, 17, 18, 19, 20],
            [21, 22, 23, 24, 25],
        ]
        expected = [
            1,
            2,
            3,
            4,
            5,
            10,
            15,
            20,
            25,
            24,
            23,
            22,
            21,
            16,
            11,
            6,
            7,
            8,
            9,
            14,
            19,
            18,
            17,
            12,
            13,
        ]
        self.assertEqual(self.solution.spiralOrder(matrix), expected)

    def test_boundary_values(self):
        """测试边界值（-100 和 100）"""
        matrix = [[100, -100], [-100, 100]]
        expected = [100, -100, 100, -100]
        self.assertEqual(self.solution.spiralOrder(matrix), expected)

        matrix = [[-100, 100, -100], [100, -100, 100], [-100, 100, -100]]
        expected = [-100, 100, -100, 100, -100, 100, -100, 100, -100]
        self.assertEqual(self.solution.spiralOrder(matrix), expected)

    def test_rectangular_matrix(self):
        """测试矩形矩阵"""
        test_cases = [
            ([[1, 2, 3, 4, 5], [6, 7, 8, 9, 10]], [1, 2, 3, 4, 5, 10, 9, 8, 7, 6]),
            ([[1, 2], [3, 4], [5, 6], [7, 8]], [1, 2, 4, 6, 8, 7, 5, 3]),
            (
                [[1, 2, 3], [4, 5, 6], [7, 8, 9], [10, 11, 12]],
                [1, 2, 3, 6, 9, 12, 11, 10, 7, 4, 5, 8],
            ),
        ]

        for matrix, expected in test_cases:
            with self.subTest(matrix=matrix):
                self.assertEqual(self.solution.spiralOrder(matrix), expected)

    def test_random_matrix(self):
        """测试随机矩阵"""
        import random

        for _ in range(20):
            rows = random.randint(1, 6)
            cols = random.randint(1, 6)
            matrix = [
                [random.randint(-100, 100) for _ in range(cols)] for _ in range(rows)
            ]

            result = self.solution.spiralOrder(matrix)

            # 验证结果长度正确
            self.assertEqual(len(result), rows * cols)

            # 验证所有元素都被包含
            flat = [num for row in matrix for num in row]
            self.assertEqual(sorted(result), sorted(flat))

    def test_all_same_values(self):
        """测试所有值相同"""
        test_cases = [
            ([[1, 1, 1], [1, 1, 1], [1, 1, 1]], [1] * 9),
            ([[0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]], [0] * 12),
            ([[5, 5], [5, 5], [5, 5]], [5] * 6),
        ]

        for matrix, expected in test_cases:
            with self.subTest(matrix=matrix):
                self.assertEqual(self.solution.spiralOrder(matrix), expected)

    def test_max_dimensions(self):
        """测试最大维度（10x10）"""
        matrix = [[i * 10 + j for j in range(10)] for i in range(10)]
        result = self.solution.spiralOrder(matrix)
        self.assertEqual(len(result), 100)
        # 验证所有元素都被包含
        flat = [num for row in matrix for num in row]
        self.assertEqual(sorted(result), sorted(flat))

    def test_min_dimensions(self):
        """测试最小维度（1x1）"""
        matrix = [[42]]
        expected = [42]
        self.assertEqual(self.solution.spiralOrder(matrix), expected)

    def test_negative_numbers(self):
        """测试负数矩阵"""
        matrix = [[-1, -2, -3], [-4, -5, -6], [-7, -8, -9]]
        expected = [-1, -2, -3, -6, -9, -8, -7, -4, -5]
        self.assertEqual(self.solution.spiralOrder(matrix), expected)

    def test_mixed_values(self):
        """测试混合值矩阵"""
        matrix = [[-1, 0, 1], [2, -3, 4], [5, -6, 7]]
        expected = [-1, 0, 1, 4, 7, -6, 5, 2, -3]
        self.assertEqual(self.solution.spiralOrder(matrix), expected)


class TestSpiralOrderEdgeCases(unittest.TestCase):
    """测试边界情况和异常处理"""

    def setUp(self):
        self.solution = Solution()

    def test_single_row_multiple_columns(self):
        """测试单行多列"""
        for n in range(1, 11):
            matrix = [[i for i in range(n)]]
            expected = list(range(n))
            with self.subTest(n=n):
                self.assertEqual(self.solution.spiralOrder(matrix), expected)

    def test_multiple_rows_single_column(self):
        """测试多行单列"""
        for n in range(1, 11):
            matrix = [[i] for i in range(n)]
            expected = list(range(n))
            with self.subTest(n=n):
                self.assertEqual(self.solution.spiralOrder(matrix), expected)

    def test_wide_matrix(self):
        """测试宽矩阵"""
        matrix = [[1, 2, 3, 4, 5], [6, 7, 8, 9, 10]]
        expected = [1, 2, 3, 4, 5, 10, 9, 8, 7, 6]
        self.assertEqual(self.solution.spiralOrder(matrix), expected)

    def test_tall_matrix(self):
        """测试高矩阵"""
        matrix = [[1, 2], [3, 4], [5, 6], [7, 8], [9, 10]]
        expected = [1, 2, 4, 6, 8, 10, 9, 7, 5, 3]
        self.assertEqual(self.solution.spiralOrder(matrix), expected)

    def test_2x2_all_negative(self):
        """测试2x2全负矩阵"""
        matrix = [[-1, -2], [-3, -4]]
        expected = [-1, -2, -4, -3]
        self.assertEqual(self.solution.spiralOrder(matrix), expected)


class TestSpiralOrderPerformance(unittest.TestCase):
    """性能测试"""

    def setUp(self):
        self.solution = Solution()

    def test_performance_10x10(self):
        """测试10x10矩阵性能"""
        import time

        matrix = [[i * 10 + j for j in range(10)] for i in range(10)]

        start = time.time()
        result = self.solution.spiralOrder(matrix)
        elapsed = time.time() - start

        self.assertEqual(len(result), 100)
        self.assertLess(elapsed, 0.001)  # 应该在1毫秒内完成

    def test_performance_worst_case(self):
        """测试最坏情况性能"""
        import time

        # 最坏情况：交替方向，需要频繁改变方向
        matrix = [[i * 10 + j for j in range(10)] for i in range(10)]

        start = time.time()
        result = self.solution.spiralOrder(matrix)
        elapsed = time.time() - start

        self.assertEqual(len(result), 100)
        self.assertLess(elapsed, 0.001)

    def test_performance_multiple_operations(self):
        """测试多次操作性能"""
        import time

        start = time.time()
        for _ in range(100):
            matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
            self.solution.spiralOrder(matrix)
        elapsed = time.time() - start

        self.assertLess(elapsed, 0.01)  # 应该在10毫秒内完成


class TestSpiralOrderComprehensive(unittest.TestCase):
    """综合测试"""

    def setUp(self):
        self.solution = Solution()

    def test_all_dimensions_up_to_5(self):
        """测试所有维度（1-5）"""
        import random

        for rows in range(1, 6):
            for cols in range(1, 6):
                matrix = [
                    [random.randint(-10, 10) for _ in range(cols)] for _ in range(rows)
                ]
                result = self.solution.spiralOrder(matrix)

                # 验证长度
                self.assertEqual(len(result), rows * cols)

                # 验证所有元素都被包含
                flat = [num for row in matrix for num in row]
                self.assertEqual(sorted(result), sorted(flat))

    def test_return_type(self):
        """测试返回类型"""
        matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
        result = self.solution.spiralOrder(matrix)
        self.assertIsInstance(result, list)
        for num in result:
            self.assertIsInstance(num, int)

    def test_matrix_with_zeros(self):
        """测试包含零的矩阵"""
        matrix = [[0, 0, 0], [0, 1, 0], [0, 0, 0]]
        expected = [0, 0, 0, 0, 0, 0, 0, 0, 1]
        self.assertEqual(self.solution.spiralOrder(matrix), expected)

    def test_identity_matrix(self):
        """测试单位矩阵"""
        matrix = [[1, 0, 0], [0, 1, 0], [0, 0, 1]]
        expected = [1, 0, 0, 0, 1, 0, 0, 0, 1]
        self.assertEqual(self.solution.spiralOrder(matrix), expected)

    def test_constant_matrix(self):
        """测试常数矩阵"""
        for value in [-5, 0, 10]:
            matrix = [[value] * 3 for _ in range(3)]
            expected = [value] * 9
            with self.subTest(value=value):
                self.assertEqual(self.solution.spiralOrder(matrix), expected)

    def test_large_values_matrix(self):
        """测试大值矩阵"""
        matrix = [[100, 100, 100], [100, -100, 100], [100, 100, 100]]
        expected = [100, 100, 100, 100, 100, 100, 100, 100, -100]
        self.assertEqual(self.solution.spiralOrder(matrix), expected)


if __name__ == "__main__":
    # 运行所有测试
    unittest.main(verbosity=2)
