import unittest
from typing import List


def convert(s: str, num_rows: int) -> str:
    """
    模拟法：使用字符串列表，逐字符填充每一行
    """
    if num_rows == 1 or num_rows >= len(s):
        return s
    
    rows: List[str] = [''] * num_rows
    
    current_row = 0
    going_down = True
    for char in s:
        rows[current_row] += char
        
        if current_row == 0:
            going_down = True
        elif current_row == num_rows - 1:
            going_down = False
        if going_down:
            current_row += 1
        else:
            current_row -= 1
    
    return ''.join(rows)


def convert_mathematical(s: str, num_rows: int) -> str:
    """
    数学法：按周期规律直接计算每个字符的位置
    """
    if num_rows == 1 or num_rows >= len(s):
        return s
    
    result = []
    cycle_len = 2 * num_rows - 2
    
    for row in range(num_rows):
        for i in range(row, len(s), cycle_len):
            result.append(s[i])
            if row != 0 and row != num_rows - 1:
                diagonal_index = i + cycle_len - 2 * row
                if diagonal_index < len(s):
                    result.append(s[diagonal_index])
    
    return ''.join(result)


def convert_optimized(s: str, num_rows: int) -> str:
    """
    优化模拟法：使用字符列表，最后join，减少字符串拼接开销
    """
    if not s or num_rows <= 0:
        return ""
    if num_rows == 1:
        return s
    if len(s) <= num_rows:
        return s
    rows: List[List[str]] = [[] for _ in range(min(num_rows, len(s)))]
    
    current_row = 0
    direction = 1  # 1 for down, -1 for up
    
    for char in s:
        rows[current_row].append(char)
        
        if current_row == 0:
            direction = 1
        elif current_row == num_rows - 1:
            direction = -1
        
        current_row += direction
    return ''.join(''.join(row) for row in rows)


class TestZigzagConversion(unittest.TestCase):

    def setUp(self):
        """在每个测试方法执行前准备测试数据"""
        self.functions = [
            convert,
            convert_mathematical,
            convert_optimized
        ]
        self.function_names = [
            "convert (模拟法)",
            "convert_mathematical (数学法)",
            "convert_optimized (优化模拟法)"
        ]

    def assertAllFunctions(self, s: str, num_rows: int, expected: str):
        """辅助方法：验证所有实现函数的结果"""
        for func, name in zip(self.functions, self.function_names):
            with self.subTest(function=name, s=s, num_rows=num_rows):
                result = func(s, num_rows)
                self.assertEqual(result, expected,
                               f"Function: {name}\n"
                               f"Input: s='{s}', num_rows={num_rows}\n"
                               f"Expected: '{expected}'\n"
                               f"Got: '{result}'")

    def test_example_1(self):
        """测试示例1：PAYPALISHIRING, 3行"""
        self.assertAllFunctions("PAYPALISHIRING", 3, "PAHNAPLSIIGYIR")

    def test_example_2(self):
        """测试示例2：PAYPALISHIRING, 4行"""
        self.assertAllFunctions("PAYPALISHIRING", 4, "PINALSIGYAHRPI")

    def test_example_3(self):
        """测试示例3：单字符"""
        self.assertAllFunctions("A", 1, "A")

    def test_num_rows_1(self):
        """测试num_rows = 1，直接返回原字符串"""
        self.assertAllFunctions("HELLO", 1, "HELLO")
        self.assertAllFunctions("ABC", 1, "ABC")

    def test_num_rows_equals_string_length(self):
        """测试num_rows等于字符串长度，直接返回原字符串"""
        self.assertAllFunctions("ABC", 3, "ABC")

    def test_num_rows_greater_than_string_length(self):
        """测试num_rows大于字符串长度，直接返回原字符串"""
        self.assertAllFunctions("ABC", 5, "ABC")

    def test_two_rows(self):
        """测试2行的情况"""
        # P Y A I H R N
        # A P L S I I G
        # 结果: PYAIHRNAPLSIIG
        self.assertAllFunctions("PAYPALISHIRING", 2, "PYAIHRNAPLSIIG")

    def test_five_rows(self):
        """测试5行的情况"""
        self.assertAllFunctions("PAYPALISHIRING", 5, "PHASIYIRPLIGAN")

    def test_empty_string(self):
        """测试空字符串"""
        # 根据约束s.length >= 1，但测试健壮性
        self.assertEqual(convert_optimized("", 3), "")

    def test_invalid_num_rows(self):
        """测试num_rows <= 0（仅convert_optimized处理了这种情况）"""
        self.assertEqual(convert_optimized("ABC", 0), "")
        self.assertEqual(convert_optimized("ABC", -1), "")

    def test_short_string(self):
        """测试短字符串"""
        self.assertAllFunctions("AB", 2, "AB")
        self.assertAllFunctions("AB", 3, "AB")

    def test_string_with_special_chars(self):
        """测试包含特殊字符（根据约束允许','和'.'）"""
        self.assertAllFunctions("A.B,C", 2, "A,CB.")

    def test_all_same_characters(self):
        """测试全部相同字符"""
        self.assertAllFunctions("AAAAAA", 3, "AAAAAA")

    def test_alternating_pattern(self):
        """测试交替模式"""
        self.assertAllFunctions("ABABABAB", 2, "AAAABBBB")

    def test_lowercase_string(self):
        """测试小写字母字符串"""
        self.assertAllFunctions("abcdefgh", 3, "aebdfhcg")

    def test_mixed_case_string(self):
        """测试大小写混合字符串"""
        self.assertAllFunctions("AbCdEfGh", 3, "AEbDfCgH")

    def test_long_string(self):
        """测试较长字符串"""
        long_s = "abcdefghijklmnopqrstuvwxyz"
        self.assertAllFunctions(long_s, 3, "aeimquybfjlnprtvxzcgkosw")

    def test_string_length_1000(self):
        """测试接近最大长度约束"""
        long_s = "a" * 1000
        self.assertAllFunctions(long_s, 10, "a" * 1000)

    def test_num_rows_1000(self):
        """测试num_rows接近最大约束"""
        s = "abc"
        self.assertAllFunctions(s, 1000, "abc")

    def test_result_type(self):
        """测试返回值类型"""
        for func, name in zip(self.functions, self.function_names):
            with self.subTest(function=name):
                result = func("ABC", 2)
                self.assertIsInstance(result, str, f"Function {name} should return str")

    def test_consistency_across_functions(self):
        """测试三种实现结果一致性（随机多组数据）"""
        test_cases = [
            ("PAYPALISHIRING", 3),
            ("PAYPALISHIRING", 4),
            ("PAYPALISHIRING", 5),
            ("ABCDEFGHIJK", 3),
            ("ABCDEFGHIJK", 4),
            ("HELLOWORLD", 3),
            ("PYTHON", 2),
            ("PYTHON", 6),
        ]
        for s, num_rows in test_cases:
            results = [func(s, num_rows) for func in self.functions]
            self.assertEqual(len(set(results)), 1,
                           f"Results inconsistent for s='{s}', num_rows={num_rows}: {results}")


def print_zigzag_pattern(s: str, num_rows: int):
    """辅助函数：可视化打印Z字形排列"""
    if num_rows == 1 or num_rows >= len(s):
        print(s)
        return
    
    rows = [''] * num_rows
    current_row = 0
    going_down = True
    
    for char in s:
        rows[current_row] += char
        if current_row == 0:
            going_down = True
        elif current_row == num_rows - 1:
            going_down = False
        current_row += 1 if going_down else -1
    
    print("Z字形排列:")
    for row in rows:
        print("  " + row)
    print("按行读取:", ''.join(rows))


def run_manual_demo():
    """手动演示运行效果"""
    print("=" * 60)
    print("Zigzag Conversion (Z字形变换) 测试演示")
    print("=" * 60)

    test_cases = [
        ("PAYPALISHIRING", 3),
        ("PAYPALISHIRING", 4),
        ("A", 1),
        ("ABCD", 2),
    ]

    for s, num_rows in test_cases:
        print(f"\n输入: s='{s}', num_rows={num_rows}")
        print_zigzag_pattern(s, num_rows)
        print("-" * 40)


if __name__ == "__main__":
    # 先运行演示
    run_manual_demo()

    # 再运行单元测试
    print("\n运行单元测试...")
    print("=" * 60)
    unittest.main(verbosity=2)