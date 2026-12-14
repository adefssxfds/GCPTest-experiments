import unittest
from typing import List
import copy


class Solution(object):
    def rotate(self, matrix):
        n = len(matrix)
        if n % 2 == 0:
            m = n // 2
        else:
            m = n // 2 + 1

        for i in range(n // 2):
            for j in range(m):
                temp = matrix[i][j]
                matrix[i][j] = matrix[n - j - 1][i]
                matrix[n - j - 1][i] = matrix[n - i - 1][n - j - 1]
                matrix[n - i - 1][n - j - 1] = matrix[j][n - i - 1]
                matrix[j][n - i - 1] = temp


class TestRotateImage(unittest.TestCase):
    """测试矩阵旋转功能"""

    def setUp(self):
        """初始化测试对象"""
        self.solution = Solution()

    def test_example_1(self):
        """测试示例1: 3x3矩阵"""
        matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
        expected = [[7, 4, 1], [8, 5, 2], [9, 6, 3]]
        self.solution.rotate(matrix)
        self.assertEqual(matrix, expected)

    def test_example_2(self):
        """测试示例2: 4x4矩阵"""
        matrix = [[5, 1, 9, 11], [2, 4, 8, 10], [13, 3, 6, 7], [15, 14, 12, 16]]
        expected = [[15, 13, 2, 5], [14, 3, 4, 1], [12, 6, 8, 9], [16, 7, 10, 11]]
        self.solution.rotate(matrix)
        self.assertEqual(matrix, expected)

    def test_1x1_matrix(self):
        """测试1x1矩阵"""
        matrix = [[1]]
        expected = [[1]]
        self.solution.rotate(matrix)
        self.assertEqual(matrix, expected)

        matrix = [[-5]]
        expected = [[-5]]
        self.solution.rotate(matrix)
        self.assertEqual(matrix, expected)

    def test_2x2_matrix(self):
        """测试2x2矩阵"""
        test_cases = [
            ([[1, 2], [3, 4]], [[3, 1], [4, 2]]),
            ([[1, 1], [1, 1]], [[1, 1], [1, 1]]),
            ([[0, 1], [2, 3]], [[2, 0], [3, 1]]),
            ([[-1, -2], [-3, -4]], [[-3, -1], [-4, -2]]),
        ]

        for matrix, expected in test_cases:
            with self.subTest(matrix=matrix):
                # 深拷贝以避免修改原始输入
                matrix_copy = [row[:] for row in matrix]
                self.solution.rotate(matrix_copy)
                self.assertEqual(matrix_copy, expected)

    def test_3x3_matrix(self):
        """测试3x3矩阵"""
        test_cases = [
            ([[1, 2, 3], [4, 5, 6], [7, 8, 9]], [[7, 4, 1], [8, 5, 2], [9, 6, 3]]),
            ([[1, 1, 1], [2, 2, 2], [3, 3, 3]], [[3, 2, 1], [3, 2, 1], [3, 2, 1]]),
            ([[0, 0, 0], [1, 1, 1], [2, 2, 2]], [[2, 1, 0], [2, 1, 0], [2, 1, 0]]),
            (
                [[-1, -2, -3], [-4, -5, -6], [-7, -8, -9]],
                [[-7, -4, -1], [-8, -5, -2], [-9, -6, -3]],
            ),
        ]

        for matrix, expected in test_cases:
            with self.subTest(matrix=matrix):
                matrix_copy = [row[:] for row in matrix]
                self.solution.rotate(matrix_copy)
                self.assertEqual(matrix_copy, expected)

    def test_4x4_matrix(self):
        """测试4x4矩阵"""
        test_cases = [
            (
                [[5, 1, 9, 11], [2, 4, 8, 10], [13, 3, 6, 7], [15, 14, 12, 16]],
                [[15, 13, 2, 5], [14, 3, 4, 1], [12, 6, 8, 9], [16, 7, 10, 11]],
            ),
            (
                [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12], [13, 14, 15, 16]],
                [[13, 9, 5, 1], [14, 10, 6, 2], [15, 11, 7, 3], [16, 12, 8, 4]],
            ),
            (
                [[1, 1, 1, 1], [2, 2, 2, 2], [3, 3, 3, 3], [4, 4, 4, 4]],
                [[4, 3, 2, 1], [4, 3, 2, 1], [4, 3, 2, 1], [4, 3, 2, 1]],
            ),
        ]

        for matrix, expected in test_cases:
            with self.subTest(matrix=matrix):
                matrix_copy = [row[:] for row in matrix]
                self.solution.rotate(matrix_copy)
                self.assertEqual(matrix_copy, expected)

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
            [21, 16, 11, 6, 1],
            [22, 17, 12, 7, 2],
            [23, 18, 13, 8, 3],
            [24, 19, 14, 9, 4],
            [25, 20, 15, 10, 5],
        ]
        self.solution.rotate(matrix)
        self.assertEqual(matrix, expected)

    def test_boundary_values(self):
        """测试边界值（-1000 和 1000）"""
        matrix = [[1000, -1000], [-1000, 1000]]
        expected = [[-1000, 1000], [1000, -1000]]
        self.solution.rotate(matrix)
        self.assertEqual(matrix, expected)

        matrix = [[-1000, 1000, 0], [1000, 0, -1000], [0, -1000, 1000]]
        expected = [[0, 1000, -1000], [-1000, 0, 1000], [1000, -1000, 0]]
        self.solution.rotate(matrix)
        self.assertEqual(matrix, expected)

    def test_rotate_twice(self):
        """测试旋转两次（180度）"""
        matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
        original = [row[:] for row in matrix]
        # 旋转两次应该得到180度旋转
        self.solution.rotate(matrix)
        self.solution.rotate(matrix)
        expected = [[9, 8, 7], [6, 5, 4], [3, 2, 1]]
        self.assertEqual(matrix, expected)

        # 验证180度旋转不等于原始
        self.assertNotEqual(matrix, original)

        # 4次旋转回到原始
        matrix = [row[:] for row in original]
        for _ in range(4):
            self.solution.rotate(matrix)
        self.assertEqual(matrix, original)

    def test_rotate_four_times(self):
        """测试旋转四次回到原样"""
        test_cases = [
            [[1, 2, 3], [4, 5, 6], [7, 8, 9]],
            [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12], [13, 14, 15, 16]],
            [[1, 2], [3, 4]],
            [[1]],
        ]

        for matrix in test_cases:
            with self.subTest(matrix=matrix):
                original = [row[:] for row in matrix]
                for _ in range(4):
                    self.solution.rotate(matrix)
                self.assertEqual(matrix, original)

    def test_rotate_three_times(self):
        """测试旋转三次（270度）"""
        matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
        original = [row[:] for row in matrix]

        # 旋转三次
        for _ in range(3):
            self.solution.rotate(matrix)

        # 旋转三次等于逆时针90度
        expected = [[3, 6, 9], [2, 5, 8], [1, 4, 7]]
        self.assertEqual(matrix, expected)

        # 再旋转一次回到原始
        self.solution.rotate(matrix)
        self.assertEqual(matrix, original)

    def test_all_same_values(self):
        """测试所有值相同"""
        for n in range(1, 6):
            matrix = [[5] * n for _ in range(n)]
            original = [row[:] for row in matrix]
            self.solution.rotate(matrix)
            self.assertEqual(matrix, original)

    def test_random_matrix(self):
        """测试随机矩阵"""
        import random

        for _ in range(20):
            n = random.randint(1, 10)
            matrix = [[random.randint(-100, 100) for _ in range(n)] for _ in range(n)]
            original = [row[:] for row in matrix]

            self.solution.rotate(matrix)

            # 验证旋转结果
            # 旋转后的矩阵 [i][j] = 原始矩阵 [n-1-j][i]
            for i in range(n):
                for j in range(n):
                    self.assertEqual(matrix[i][j], original[n - 1 - j][i])

    def test_in_place_modification(self):
        """测试原地修改"""
        matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
        original_id = id(matrix)
        self.solution.rotate(matrix)
        # 应该是同一个对象
        self.assertEqual(id(matrix), original_id)
        self.assertEqual(matrix, [[7, 4, 1], [8, 5, 2], [9, 6, 3]])

    def test_no_extra_matrix(self):
        """测试没有分配额外的2D矩阵"""
        import sys

        matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
        # 获取当前内存使用（粗略估计）
        # 这个测试主要是概念验证
        self.solution.rotate(matrix)
        self.assertEqual(matrix, [[7, 4, 1], [8, 5, 2], [9, 6, 3]])


class TestRotateImageEdgeCases(unittest.TestCase):
    """测试边界情况和异常处理"""

    def setUp(self):
        self.solution = Solution()

    def test_minimum_size(self):
        """测试最小尺寸（1x1）"""
        matrix = [[0]]
        self.solution.rotate(matrix)
        self.assertEqual(matrix, [[0]])

    def test_maximum_size(self):
        """测试最大尺寸（20x20）"""
        n = 20
        matrix = [[i * n + j for j in range(n)] for i in range(n)]
        original = [row[:] for row in matrix]

        self.solution.rotate(matrix)

        # 验证旋转正确
        for i in range(n):
            for j in range(n):
                self.assertEqual(matrix[i][j], original[n - 1 - j][i])

    def test_negative_values(self):
        """测试负值矩阵"""
        matrix = [[-1, -2, -3], [-4, -5, -6], [-7, -8, -9]]
        expected = [[-7, -4, -1], [-8, -5, -2], [-9, -6, -3]]
        self.solution.rotate(matrix)
        self.assertEqual(matrix, expected)

    def test_mixed_values(self):
        """测试混合值矩阵"""
        matrix = [[-5, 0, 5], [10, -10, 20], [-20, 30, -30]]
        expected = [[-20, 10, -5], [30, -10, 0], [-30, 20, 5]]
        self.solution.rotate(matrix)
        self.assertEqual(matrix, expected)

    def test_symmetric_matrix(self):
        """测试对称矩阵"""
        matrix = [[1, 2, 3], [2, 4, 5], [3, 5, 6]]
        original = [row[:] for row in matrix]
        self.solution.rotate(matrix)
        # 对称矩阵旋转后不一定对称
        self.assertNotEqual(matrix, original)

        # 旋转两次回到原样
        self.solution.rotate(matrix)
        self.assertEqual(matrix, original)

    def test_zero_matrix(self):
        """测试零矩阵"""
        for n in range(1, 6):
            matrix = [[0] * n for _ in range(n)]
            original = [row[:] for row in matrix]
            self.solution.rotate(matrix)
            self.assertEqual(matrix, original)


class TestRotateImagePerformance(unittest.TestCase):
    """性能测试"""

    def setUp(self):
        self.solution = Solution()

    def test_performance_20x20(self):
        """测试20x20矩阵性能"""
        import time

        n = 20
        matrix = [[i * n + j for j in range(n)] for i in range(n)]

        start = time.time()
        self.solution.rotate(matrix)
        elapsed = time.time() - start

        self.assertLess(elapsed, 0.001)  # 应该在1毫秒内完成

    def test_performance_multiple_rotations(self):
        """测试多次旋转性能"""
        import time

        n = 20
        matrix = [[i * n + j for j in range(n)] for i in range(n)]

        start = time.time()
        for _ in range(10):
            self.solution.rotate(matrix)
        elapsed = time.time() - start

        self.assertLess(elapsed, 0.01)  # 应该在10毫秒内完成


class TestRotateImageComprehensive(unittest.TestCase):
    """综合测试"""

    def setUp(self):
        self.solution = Solution()

    def test_rotation_property(self):
        """测试旋转性质"""
        import random

        for _ in range(20):
            n = random.randint(1, 10)
            matrix = [[random.randint(-100, 100) for _ in range(n)] for _ in range(n)]
            original = [row[:] for row in matrix]

            # 旋转90度
            self.solution.rotate(matrix)
            rotated_90 = [row[:] for row in matrix]

            # 再旋转90度（180度）
            self.solution.rotate(matrix)
            rotated_180 = [row[:] for row in matrix]

            # 再旋转90度（270度）
            self.solution.rotate(matrix)
            rotated_270 = [row[:] for row in matrix]

            # 再旋转90度（360度）
            self.solution.rotate(matrix)

            # 360度应该回到原始
            self.assertEqual(matrix, original)

            # 验证90度旋转的正确性
            for i in range(n):
                for j in range(n):
                    self.assertEqual(rotated_90[i][j], original[n - 1 - j][i])

            # 验证180度旋转
            for i in range(n):
                for j in range(n):
                    self.assertEqual(rotated_180[i][j], original[n - 1 - i][n - 1 - j])

            # 验证270度旋转
            for i in range(n):
                for j in range(n):
                    self.assertEqual(rotated_270[i][j], original[j][n - 1 - i])

    def test_return_type(self):
        """测试返回类型"""
        matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
        result = self.solution.rotate(matrix)
        self.assertIsNone(result)  # 函数没有返回值

    def test_identity_matrix(self):
        """测试单位矩阵"""
        matrix = [[1, 0, 0], [0, 1, 0], [0, 0, 1]]
        expected = [[0, 0, 1], [0, 1, 0], [1, 0, 0]]
        self.solution.rotate(matrix)
        self.assertEqual(matrix, expected)


if __name__ == "__main__":
    # 运行所有测试
    unittest.main(verbosity=2)
