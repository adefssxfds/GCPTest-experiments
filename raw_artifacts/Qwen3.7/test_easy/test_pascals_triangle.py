import unittest
from typing import List


def generate(num_rows: int) -> List[List[int]]:
    """预分配数组法"""
    if num_rows <= 0:
        return []
    
    triangle = []
    
    for row_num in range(num_rows):
        row = [0] * (row_num + 1)
        row[0] = row[-1] = 1

        for col in range(1, row_num):
            row[col] = triangle[row_num - 1][col - 1] + triangle[row_num - 1][col]
        
        triangle.append(row)
    
    return triangle


def generate_optimized(num_rows: int) -> List[List[int]]:
    """逐步构建法"""
    triangle = []
    
    for i in range(num_rows):
        if i == 0:
            triangle.append([1])
        else:
            prev_row = triangle[i - 1]
            new_row = [1]  # First element is always 1
            
            # Add adjacent elements from previous row
            for j in range(1, i):
                new_row.append(prev_row[j - 1] + prev_row[j])
            
            new_row.append(1)  # Last element is always 1
            triangle.append(new_row)
    
    return triangle


def generate_mathematical(num_rows: int) -> List[List[int]]:
    """数学公式法（组合数 C(n,k)）"""
    triangle = []
    
    for n in range(num_rows):
        row = []
        for k in range(n + 1):
            if k == 0 or k == n:
                val = 1
            else:
                val = 1
                for i in range(min(k, n - k)):
                    val = val * (n - i) // (i + 1)
            row.append(val)
        triangle.append(row)
    
    return triangle


class TestGeneratePascalsTriangle(unittest.TestCase):
    
    def setUp(self):
        """定义测试用例：(输入行数, 期望输出)"""
        self.test_cases = [
            (1, [[1]]),
            (2, [[1], [1, 1]]),
            (3, [[1], [1, 1], [1, 2, 1]]),
            (4, [[1], [1, 1], [1, 2, 1], [1, 3, 3, 1]]),
            (5, [[1], [1, 1], [1, 2, 1], [1, 3, 3, 1], [1, 4, 6, 4, 1]]),
            (6, [[1], [1, 1], [1, 2, 1], [1, 3, 3, 1], [1, 4, 6, 4, 1], [1, 5, 10, 10, 5, 1]]),
            (7, [[1], [1, 1], [1, 2, 1], [1, 3, 3, 1], [1, 4, 6, 4, 1], [1, 5, 10, 10, 5, 1], [1, 6, 15, 20, 15, 6, 1]]),
            (10, [
                [1],
                [1, 1],
                [1, 2, 1],
                [1, 3, 3, 1],
                [1, 4, 6, 4, 1],
                [1, 5, 10, 10, 5, 1],
                [1, 6, 15, 20, 15, 6, 1],
                [1, 7, 21, 35, 35, 21, 7, 1],
                [1, 8, 28, 56, 70, 56, 28, 8, 1],
                [1, 9, 36, 84, 126, 126, 84, 36, 9, 1]
            ]),
        ]
    
    def _run_test_for_method(self, method):
        """辅助方法：对指定函数运行所有测试用例"""
        for num_rows, expected in self.test_cases:
            with self.subTest(method=method.__name__, num_rows=num_rows):
                result = method(num_rows)
                self.assertEqual(
                    result, expected,
                    f"输入 numRows={num_rows}，期望 {expected}，实际得到 {result}"
                )
    
    def test_generate(self):
        """测试 generate（预分配数组法）"""
        self._run_test_for_method(generate)
    
    def test_generate_optimized(self):
        """测试 generate_optimized（逐步构建法）"""
        self._run_test_for_method(generate_optimized)
    
    def test_generate_mathematical(self):
        """测试 generate_mathematical（数学公式法）"""
        self._run_test_for_method(generate_mathematical)
    
    def test_all_methods_consistency(self):
        """验证三种方法对所有用例的输出结果完全一致"""
        for num_rows, expected in self.test_cases:
            with self.subTest(num_rows=num_rows):
                result1 = generate(num_rows)
                result2 = generate_optimized(num_rows)
                result3 = generate_mathematical(num_rows)
                self.assertEqual(result1, result2)
                self.assertEqual(result2, result3)
                self.assertEqual(result1, expected)
    
    def test_edge_cases(self):
        """测试边界情况"""
        # numRows = 1（最小值）
        self.assertEqual(generate(1), [[1]])
        self.assertEqual(generate_optimized(1), [[1]])
        self.assertEqual(generate_mathematical(1), [[1]])
        
        # numRows = 30（最大值）
        result1 = generate(30)
        result2 = generate_optimized(30)
        result3 = generate_mathematical(30)
        self.assertEqual(result1, result2)
        self.assertEqual(result2, result3)
        self.assertEqual(len(result1), 30)  # 应该有30行
        self.assertEqual(len(result1[29]), 30)  # 最后一行应该有30个元素
        self.assertEqual(result1[29][0], 1)  # 每行首尾都是1
        self.assertEqual(result1[29][-1], 1)


if __name__ == "__main__":
    unittest.main(verbosity=2)