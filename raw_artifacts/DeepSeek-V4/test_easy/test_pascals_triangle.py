import unittest
from typing import List

# ==================== 您的三个函数实现 ====================


def generate(num_rows: int) -> List[List[int]]:
    """使用二维数组逐行构建Pascal三角形"""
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
    """优化版本：使用前一行的数据构建新行"""
    if num_rows <= 0:
        return []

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
    """使用组合数公式（二项式系数）直接计算每个元素"""
    if num_rows <= 0:
        return []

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


# ==================== 单元测试类 ====================


class TestPascalTriangle(unittest.TestCase):
    """Pascal三角形生成函数的完整测试套件"""

    # ---------- 基本功能测试 ----------

    def test_example_1(self):
        """测试示例1：numRows = 5"""
        expected = [[1], [1, 1], [1, 2, 1], [1, 3, 3, 1], [1, 4, 6, 4, 1]]
        self.assertEqual(generate(5), expected)
        self.assertEqual(generate_optimized(5), expected)
        self.assertEqual(generate_mathematical(5), expected)

    def test_example_2(self):
        """测试示例2：numRows = 1"""
        expected = [[1]]
        self.assertEqual(generate(1), expected)
        self.assertEqual(generate_optimized(1), expected)
        self.assertEqual(generate_mathematical(1), expected)

    # ---------- 边界条件测试 ----------

    def test_zero_rows(self):
        """测试0行（虽然题目约束是>=1，但验证函数的健壮性）"""
        expected = []
        self.assertEqual(generate(0), expected)
        self.assertEqual(generate_optimized(0), expected)
        self.assertEqual(generate_mathematical(0), expected)

    def test_negative_rows(self):
        """测试负数行（验证函数能正确处理异常输入）"""
        expected = []
        self.assertEqual(generate(-5), expected)
        self.assertEqual(generate_optimized(-5), expected)
        self.assertEqual(generate_mathematical(-5), expected)

    # ---------- 小规模测试 ----------

    def test_two_rows(self):
        """测试2行"""
        expected = [[1], [1, 1]]
        self.assertEqual(generate(2), expected)
        self.assertEqual(generate_optimized(2), expected)
        self.assertEqual(generate_mathematical(2), expected)

    def test_three_rows(self):
        """测试3行"""
        expected = [[1], [1, 1], [1, 2, 1]]
        self.assertEqual(generate(3), expected)
        self.assertEqual(generate_optimized(3), expected)
        self.assertEqual(generate_mathematical(3), expected)

    def test_four_rows(self):
        """测试4行"""
        expected = [[1], [1, 1], [1, 2, 1], [1, 3, 3, 1]]
        self.assertEqual(generate(4), expected)
        self.assertEqual(generate_optimized(4), expected)
        self.assertEqual(generate_mathematical(4), expected)

    # ---------- 行属性测试 ----------

    def test_row_lengths(self):
        """测试每一行的长度是否正确（第n行应该有n+1个元素）"""
        for n in range(1, 31):
            result = generate(n)
            for i, row in enumerate(result):
                self.assertEqual(len(row), i + 1, f"第{n}行第{i}行长度不正确")

    def test_first_and_last_elements(self):
        """测试每行的第一个和最后一个元素是否都是1"""
        for n in range(1, 31):
            result = generate(n)
            for row in result:
                self.assertEqual(row[0], 1, "每行第一个元素应为1")
                self.assertEqual(row[-1], 1, "每行最后一个元素应为1")

    def test_symmetry(self):
        """测试Pascal三角形的对称性（每行左右对称）"""
        for n in range(1, 31):
            result = generate(n)
            for row in result:
                for i in range(len(row) // 2):
                    self.assertEqual(
                        row[i],
                        row[len(row) - 1 - i],
                        f"行 {row} 不对称，位置 {i} 和 {len(row) - 1 - i} 不相等",
                    )

    def test_sum_of_row(self):
        """测试每行元素之和是否为2^n（第n行从n=0开始）"""
        for n in range(1, 31):
            result = generate(n)
            for i, row in enumerate(result):
                expected_sum = 2**i
                actual_sum = sum(row)
                self.assertEqual(
                    actual_sum,
                    expected_sum,
                    f"第{i}行元素和应为{expected_sum}，实际为{actual_sum}",
                )

    # ---------- 一致性测试 ----------

    def test_consistency_all_methods(self):
        """测试三种方法生成的结果是否完全一致"""
        for n in range(1, 31):
            result1 = generate(n)
            result2 = generate_optimized(n)
            result3 = generate_mathematical(n)

            self.assertEqual(
                result1, result2, f"方法generate和generate_optimized在n={n}时不一致"
            )
            self.assertEqual(
                result2,
                result3,
                f"方法generate_optimized和generate_mathematical在n={n}时不一致",
            )
            self.assertEqual(
                result1, result3, f"方法generate和generate_mathematical在n={n}时不一致"
            )

    # ---------- 特定值测试 ----------

    def test_row_5_values(self):
        """测试第5行的具体数值"""
        expected_row_5 = [1, 4, 6, 4, 1]
        result = generate(6)  # numRows=6，索引从0开始，第5行是最后一行的索引为5
        self.assertEqual(result[5], expected_row_5)

    def test_row_6_values(self):
        """测试第6行的具体数值"""
        expected_row_6 = [1, 5, 10, 10, 5, 1]
        result = generate(7)
        self.assertEqual(result[6], expected_row_6)

    def test_row_10_values(self):
        """测试第10行的具体数值"""
        expected_row_10 = [1, 9, 36, 84, 126, 126, 84, 36, 9, 1]
        result = generate(11)
        self.assertEqual(result[10], expected_row_10)

    # ---------- 性能测试（简单） ----------

    def test_max_rows(self):
        """测试最大行数30，确保不会出错"""
        try:
            result = generate(30)
            self.assertEqual(len(result), 30)
            self.assertEqual(len(result[-1]), 30)

            result2 = generate_optimized(30)
            self.assertEqual(len(result2), 30)

            result3 = generate_mathematical(30)
            self.assertEqual(len(result3), 30)
        except Exception as e:
            self.fail(f"处理30行时出现异常: {e}")

    # ---------- 类型测试 ----------

    def test_return_type(self):
        """测试返回类型是否正确"""
        result = generate(5)
        self.assertIsInstance(result, list)
        self.assertIsInstance(result[0], list)
        self.assertIsInstance(result[0][0], int)

        result = generate_optimized(5)
        self.assertIsInstance(result, list)
        self.assertIsInstance(result[0], list)

        result = generate_mathematical(5)
        self.assertIsInstance(result, list)
        self.assertIsInstance(result[0], list)


# ==================== 辅助测试函数（非单元测试） ====================


def print_test_summary():
    """打印所有测试的摘要信息"""
    print("\n" + "=" * 60)
    print("Pascal三角形生成函数测试摘要")
    print("=" * 60)

    functions = [
        ("generate", generate),
        ("generate_optimized", generate_optimized),
        ("generate_mathematical", generate_mathematical),
    ]

    test_cases = [
        (1, [[1]]),
        (2, [[1], [1, 1]]),
        (3, [[1], [1, 1], [1, 2, 1]]),
        (5, [[1], [1, 1], [1, 2, 1], [1, 3, 3, 1], [1, 4, 6, 4, 1]]),
    ]

    for name, func in functions:
        print(f"\n函数: {name}")
        print("-" * 40)
        all_passed = True

        for num_rows, expected in test_cases:
            try:
                result = func(num_rows)
                passed = result == expected
                status = "✓" if passed else "✗"
                print(f"  {status} numRows={num_rows}: {passed}")
                if not passed:
                    print(f"      期望: {expected}")
                    print(f"      实际: {result}")
                    all_passed = False
            except Exception as e:
                print(f"  ✗ numRows={num_rows}: 异常 - {e}")
                all_passed = False

        print(f"  总体: {'全部通过 ✓' if all_passed else '存在失败 ✗'}")


def visualize_pascal(n: int):
    """可视化打印Pascal三角形"""
    result = generate(n)
    max_width = len(str(result[-1])) + 2

    print(f"\nPascal三角形 (前{n}行):")
    print("-" * 50)

    for row in result:
        # 居中对齐打印
        row_str = " ".join(str(x) for x in row)
        print(row_str.center(max_width * n))


# ==================== 主程序 ====================

if __name__ == "__main__":
    # 方式1: 运行完整的单元测试
    print("运行单元测试...")
    print("=" * 60)
    unittest.main(argv=[""], exit=False, verbosity=2)

    # 方式2: 运行简化的测试摘要
    print("\n\n运行简化测试摘要...")
    print_test_summary()

    # 方式3: 可视化显示Pascal三角形
    visualize_pascal(10)

    # 方式4: 测试三个函数的一致性
    print("\n测试三种方法的一致性 (1-30行):")
    print("-" * 40)
    consistent = True
    for n in range(1, 31):
        r1 = generate(n)
        r2 = generate_optimized(n)
        r3 = generate_mathematical(n)

        if r1 == r2 == r3:
            if n % 10 == 0:  # 每10行打印一次进度
                print(f"  ✓ n={n}: 一致")
        else:
            print(f"  ✗ n={n}: 不一致!")
            consistent = False

    print(f"一致性测试: {'全部通过 ✓' if consistent else '存在不一致 ✗'}")

    print("\n" + "=" * 60)
    print("所有测试完成！")
    print("=" * 60)
