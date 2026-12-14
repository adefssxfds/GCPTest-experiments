import unittest


class Solution(object):
    def spiralOrder(self, matrix):
        """
        :type matrix: List[List[int]]
        :rtype: List[int]
        """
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

    def setUp(self):
        """在每个测试方法执行前创建 Solution 实例"""
        self.solution = Solution()

    def assertSpiralOrder(self, matrix, expected):
        """辅助方法：验证 spiralOrder 结果"""
        result = self.solution.spiralOrder(matrix)
        self.assertEqual(result, expected,
                        f"Input matrix: {matrix}\n"
                        f"Expected: {expected}\n"
                        f"Got: {result}")

    def test_example_1(self):
        """测试示例1：3x3 矩阵"""
        matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
        expected = [1, 2, 3, 6, 9, 8, 7, 4, 5]
        self.assertSpiralOrder(matrix, expected)

    def test_example_2(self):
        """测试示例2：3x4 矩阵"""
        matrix = [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]]
        expected = [1, 2, 3, 4, 8, 12, 11, 10, 9, 5, 6, 7]
        self.assertSpiralOrder(matrix, expected)

    def test_single_element(self):
        """测试单元素矩阵"""
        matrix = [[5]]
        expected = [5]
        self.assertSpiralOrder(matrix, expected)

    def test_single_row(self):
        """测试单行矩阵"""
        matrix = [[1, 2, 3, 4, 5]]
        expected = [1, 2, 3, 4, 5]
        self.assertSpiralOrder(matrix, expected)

    def test_single_column(self):
        """测试单列矩阵"""
        matrix = [[1], [2], [3], [4], [5]]
        expected = [1, 2, 3, 4, 5]
        self.assertSpiralOrder(matrix, expected)

    def test_2x2_matrix(self):
        """测试2x2矩阵"""
        matrix = [[1, 2], [3, 4]]
        expected = [1, 2, 4, 3]
        self.assertSpiralOrder(matrix, expected)

    def test_2x3_matrix(self):
        """测试2x3矩阵"""
        matrix = [[1, 2, 3], [4, 5, 6]]
        expected = [1, 2, 3, 6, 5, 4]
        self.assertSpiralOrder(matrix, expected)

    def test_3x2_matrix(self):
        """测试3x2矩阵"""
        matrix = [[1, 2], [3, 4], [5, 6]]
        expected = [1, 2, 4, 6, 5, 3]
        self.assertSpiralOrder(matrix, expected)

    def test_4x4_matrix(self):
        """测试4x4矩阵"""
        matrix = [
            [1, 2, 3, 4],
            [5, 6, 7, 8],
            [9, 10, 11, 12],
            [13, 14, 15, 16]
        ]
        expected = [1, 2, 3, 4, 8, 12, 16, 15, 14, 13, 9, 5, 6, 7, 11, 10]
        self.assertSpiralOrder(matrix, expected)

    def test_1x5_matrix(self):
        """测试1x5矩阵（单行）"""
        matrix = [[1, 2, 3, 4, 5]]
        expected = [1, 2, 3, 4, 5]
        self.assertSpiralOrder(matrix, expected)

    def test_5x1_matrix(self):
        """测试5x1矩阵（单列）"""
        matrix = [[1], [2], [3], [4], [5]]
        expected = [1, 2, 3, 4, 5]
        self.assertSpiralOrder(matrix, expected)

    def test_with_negative_numbers(self):
        """测试包含负数的矩阵"""
        matrix = [[-1, -2, -3], [-4, -5, -6], [-7, -8, -9]]
        expected = [-1, -2, -3, -6, -9, -8, -7, -4, -5]
        self.assertSpiralOrder(matrix, expected)

    def test_with_mixed_numbers(self):
        """测试包含正负混合数的矩阵"""
        matrix = [[-1, 2, -3], [4, -5, 6], [-7, 8, -9]]
        expected = [-1, 2, -3, 6, -9, 8, -7, 4, -5]
        self.assertSpiralOrder(matrix, expected)

    def test_with_zeros(self):
        """测试包含0的矩阵"""
        matrix = [[0, 0, 0], [0, 1, 0], [0, 0, 0]]
        expected = [0, 0, 0, 0, 0, 0, 0, 0, 1]
        self.assertSpiralOrder(matrix, expected)

    def test_3x5_matrix(self):
        """测试3x5矩阵（宽大于高）"""
        matrix = [
            [1, 2, 3, 4, 5],
            [6, 7, 8, 9, 10],
            [11, 12, 13, 14, 15]
        ]
        expected = [1, 2, 3, 4, 5, 10, 15, 14, 13, 12, 11, 6, 7, 8, 9]
        self.assertSpiralOrder(matrix, expected)

    def test_5x3_matrix(self):
        """测试5x3矩阵（高大于宽）"""
        matrix = [
            [1, 2, 3],
            [4, 5, 6],
            [7, 8, 9],
            [10, 11, 12],
            [13, 14, 15]
        ]
        expected = [1, 2, 3, 6, 9, 12, 15, 14, 13, 10, 7, 4, 5, 8, 11]
        self.assertSpiralOrder(matrix, expected)

    def test_max_size_10x10(self):
        """测试最大尺寸10x10矩阵"""
        matrix = [[i * 10 + j + 1 for j in range(10)] for i in range(10)]
        expected = [
            1, 2, 3, 4, 5, 6, 7, 8, 9, 10,
            20, 30, 40, 50, 60, 70, 80, 90, 100,
            99, 98, 97, 96, 95, 94, 93, 92, 91,
            81, 71, 61, 51, 41, 31, 21, 11,
            12, 13, 14, 15, 16, 17, 18, 19,
            29, 39, 49, 59, 69, 79, 89,
            88, 87, 86, 85, 84, 83, 82,
            72, 62, 52, 42, 32, 22,
            23, 24, 25, 26, 27, 28,
            38, 48, 58, 68, 78,
            77, 76, 75, 74, 73,
            63, 53, 43, 33,
            34, 35, 36, 37,
            47, 57, 67,
            66, 65, 64,
            54, 44,
            45, 46,
            56,
            55
        ]
        self.assertSpiralOrder(matrix, expected)

    def test_result_length_matches_elements_count(self):
        """测试返回结果长度等于矩阵元素总数"""
        matrix = [[1, 2, 3], [4, 5, 6]]
        result = self.solution.spiralOrder(matrix)
        self.assertEqual(len(result), 6)

    def test_all_elements_visited_once(self):
        """测试所有元素恰好被访问一次（无重复、无遗漏）"""
        matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
        result = self.solution.spiralOrder(matrix)
        # 将结果和原矩阵所有元素都排序后比较
        expected_elements = sorted([1, 2, 3, 4, 5, 6, 7, 8, 9])
        self.assertEqual(sorted(result), expected_elements)


def print_matrix(matrix):
    """辅助函数：格式化打印矩阵"""
    for row in matrix:
        print("  " + str(row))


def run_manual_demo():
    """手动演示运行效果"""
    print("=" * 60)
    print("Spiral Order (螺旋遍历矩阵) 测试演示")
    print("=" * 60)

    solution = Solution()

    test_cases = [
        [[1, 2, 3], [4, 5, 6], [7, 8, 9]],
        [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]],
        [[1]],
        [[1, 2, 3, 4, 5]],
        [[1], [2], [3], [4], [5]],
        [[-1, -2, -3], [-4, -5, -6], [-7, -8, -9]],
    ]

    for matrix in test_cases:
        print(f"输入矩阵:")
        print_matrix(matrix)
        result = solution.spiralOrder(matrix)
        print(f"螺旋顺序: {result}")
        print("-" * 40)


if __name__ == "__main__":
    # 先运行演示
    run_manual_demo()

    # 再运行单元测试
    print("运行单元测试...")
    print("=" * 60)
    unittest.main(verbosity=2)