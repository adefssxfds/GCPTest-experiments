import unittest
import copy


class Solution(object):
    def rotate(self, matrix):
        """
        :type matrix: List[List[int]]
        :rtype: None Do not return anything, modify matrix in-place instead.
        """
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


class MatrixTestHelper:
    """矩阵测试辅助工具类"""

    @staticmethod
    def print_matrix(matrix):
        """格式化打印矩阵"""
        if not matrix:
            return "Empty"
        return "\n".join(["  [" + ", ".join(map(str, row)) + "]" for row in matrix])


class TestRotate(unittest.TestCase):

    def setUp(self):
        """在每个测试方法执行前创建 Solution 实例"""
        self.solution = Solution()
        self.helper = MatrixTestHelper()

    def assertRotate(self, input_matrix, expected_matrix):
        """辅助方法：验证 rotate 结果"""
        # 深拷贝输入，用于打印对比
        input_copy = copy.deepcopy(input_matrix)
        # 执行旋转（原地修改）
        self.solution.rotate(input_matrix)
        # 验证结果
        self.assertEqual(input_matrix, expected_matrix,
                        f"Input:\n{self.helper.print_matrix(input_copy)}\n"
                        f"Expected:\n{self.helper.print_matrix(expected_matrix)}\n"
                        f"Got:\n{self.helper.print_matrix(input_matrix)}")

    def test_example_1(self):
        """测试示例1: 3x3 矩阵"""
        matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
        expected = [[7, 4, 1], [8, 5, 2], [9, 6, 3]]
        self.assertRotate(matrix, expected)

    def test_example_2(self):
        """测试示例2: 4x4 矩阵"""
        matrix = [[5, 1, 9, 11], [2, 4, 8, 10], [13, 3, 6, 7], [15, 14, 12, 16]]
        expected = [[15, 13, 2, 5], [14, 3, 4, 1], [12, 6, 8, 9], [16, 7, 10, 11]]
        self.assertRotate(matrix, expected)

    def test_single_element(self):
        """测试 1x1 矩阵"""
        matrix = [[1]]
        expected = [[1]]
        self.assertRotate(matrix, expected)

    def test_2x2_matrix(self):
        """测试 2x2 矩阵"""
        matrix = [[1, 2], [3, 4]]
        expected = [[3, 1], [4, 2]]
        self.assertRotate(matrix, expected)

    def test_5x5_matrix(self):
        """测试 5x5 矩阵（奇数尺寸）"""
        matrix = [
            [1, 2, 3, 4, 5],
            [6, 7, 8, 9, 10],
            [11, 12, 13, 14, 15],
            [16, 17, 18, 19, 20],
            [21, 22, 23, 24, 25]
        ]
        expected = [
            [21, 16, 11, 6, 1],
            [22, 17, 12, 7, 2],
            [23, 18, 13, 8, 3],
            [24, 19, 14, 9, 4],
            [25, 20, 15, 10, 5]
        ]
        self.assertRotate(matrix, expected)

    def test_6x6_matrix(self):
        """测试 6x6 矩阵（偶数尺寸）"""
        matrix = [
            [1, 2, 3, 4, 5, 6],
            [7, 8, 9, 10, 11, 12],
            [13, 14, 15, 16, 17, 18],
            [19, 20, 21, 22, 23, 24],
            [25, 26, 27, 28, 29, 30],
            [31, 32, 33, 34, 35, 36]
        ]
        expected = [
            [31, 25, 19, 13, 7, 1],
            [32, 26, 20, 14, 8, 2],
            [33, 27, 21, 15, 9, 3],
            [34, 28, 22, 16, 10, 4],
            [35, 29, 23, 17, 11, 5],
            [36, 30, 24, 18, 12, 6]
        ]
        self.assertRotate(matrix, expected)

    def test_all_same_elements(self):
        """测试所有元素相同"""
        matrix = [[1, 1, 1], [1, 1, 1], [1, 1, 1]]
        expected = [[1, 1, 1], [1, 1, 1], [1, 1, 1]]
        self.assertRotate(matrix, expected)

    def test_with_negative_values(self):
        """测试包含负数"""
        matrix = [[-1, -2, -3], [-4, -5, -6], [-7, -8, -9]]
        expected = [[-7, -4, -1], [-8, -5, -2], [-9, -6, -3]]
        self.assertRotate(matrix, expected)

    def test_with_mixed_values(self):
        """测试包含正负混合值"""
        matrix = [[-1, 2, -3], [4, -5, 6], [-7, 8, -9]]
        expected = [[-7, 4, -1], [8, -5, 2], [-9, 6, -3]]
        self.assertRotate(matrix, expected)

    def test_with_zeros(self):
        """测试包含零值"""
        matrix = [[0, 0, 1], [0, 1, 0], [1, 0, 0]]
        expected = [[1, 0, 0], [0, 1, 0], [0, 0, 1]]
        self.assertRotate(matrix, expected)

    def test_sequential_numbers_4x4(self):
        """测试 4x4 顺序数字"""
        matrix = [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12], [13, 14, 15, 16]]
        expected = [[13, 9, 5, 1], [14, 10, 6, 2], [15, 11, 7, 3], [16, 12, 8, 4]]
        self.assertRotate(matrix, expected)

    def test_max_size_20x20(self):
        """测试最大尺寸 20x20"""
        # 生成 20x20 矩阵，值为 1 到 400
        matrix = [[i * 20 + j + 1 for j in range(20)] for i in range(20)]
        # 计算期望结果：旋转90度后，原 matrix[i][j] 会到位置 [j][19-i]
        expected = [[0] * 20 for _ in range(20)]
        for i in range(20):
            for j in range(20):
                expected[j][19 - i] = matrix[i][j]
        self.assertRotate(matrix, expected)


def run_manual_demo():
    """手动演示运行效果"""
    print("=" * 60)
    print("Rotate Image 测试演示")
    print("=" * 60)

    solution = Solution()
    helper = MatrixTestHelper()

    test_cases = [
        [[1, 2, 3], [4, 5, 6], [7, 8, 9]],
        [[5, 1, 9, 11], [2, 4, 8, 10], [13, 3, 6, 7], [15, 14, 12, 16]],
        [[1]],
        [[1, 2], [3, 4]],
        [[-1, 2, -3], [4, -5, 6], [-7, 8, -9]],
    ]

    for matrix in test_cases:
        print(f"原矩阵:")
        print(helper.print_matrix(matrix))
        solution.rotate(matrix)
        print(f"旋转90度后:")
        print(helper.print_matrix(matrix))
        print("-" * 40)


if __name__ == "__main__":
    # 先运行演示
    run_manual_demo()

    # 再运行单元测试
    print("运行单元测试...")
    print("=" * 60)
    unittest.main(verbosity=2)