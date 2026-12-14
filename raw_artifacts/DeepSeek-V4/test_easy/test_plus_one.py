import unittest
from typing import List
import time

# ==================== 您的三个函数实现 ====================


def plus_one(digits: List[int]) -> List[int]:
    """从后往前遍历，处理进位"""
    for i in range(len(digits) - 1, -1, -1):
        if digits[i] < 9:
            digits[i] += 1
            return digits
        digits[i] = 0
    return [1] + digits


def plus_one_alternative(digits: List[int]) -> List[int]:
    """使用进位变量，不修改原数组"""
    carry = 1
    result = digits[:]

    for i in range(len(result) - 1, -1, -1):
        total = result[i] + carry
        result[i] = total % 10
        carry = total // 10

        if carry == 0:
            break

    if carry > 0:
        return [carry] + result

    return result


def plus_one_string_conversion(digits: List[int]) -> List[int]:
    """转换为字符串再转回数字"""
    num = int("".join(map(str, digits)))
    num += 1
    return [int(d) for d in str(num)]


# ==================== 单元测试类 ====================


class TestPlusOne(unittest.TestCase):
    """加一函数的完整测试套件"""

    # ---------- 基本功能测试 ----------

    def test_example_1(self):
        """测试示例1: [1,2,3] -> [1,2,4]"""
        expected = [1, 2, 4]
        self.assertEqual(plus_one([1, 2, 3]), expected)
        self.assertEqual(plus_one_alternative([1, 2, 3]), expected)
        self.assertEqual(plus_one_string_conversion([1, 2, 3]), expected)

    def test_example_2(self):
        """测试示例2: [4,3,2,1] -> [4,3,2,2]"""
        expected = [4, 3, 2, 2]
        self.assertEqual(plus_one([4, 3, 2, 1]), expected)
        self.assertEqual(plus_one_alternative([4, 3, 2, 1]), expected)
        self.assertEqual(plus_one_string_conversion([4, 3, 2, 1]), expected)

    def test_example_3(self):
        """测试示例3: [9] -> [1,0]"""
        expected = [1, 0]
        self.assertEqual(plus_one([9]), expected)
        self.assertEqual(plus_one_alternative([9]), expected)
        self.assertEqual(plus_one_string_conversion([9]), expected)

    # ---------- 边界条件测试 ----------

    def test_single_digit_not_nine(self):
        """测试一位数（非9）"""
        test_cases = [
            ([0], [1]),
            ([1], [2]),
            ([5], [6]),
            ([8], [9]),
        ]
        for digits, expected in test_cases:
            self.assertEqual(plus_one(digits[:]), expected)  # 使用副本避免修改原数组
            self.assertEqual(plus_one_alternative(digits), expected)
            self.assertEqual(plus_one_string_conversion(digits), expected)

    def test_single_digit_nine(self):
        """测试一位数（9）"""
        expected = [1, 0]
        self.assertEqual(plus_one([9]), expected)
        self.assertEqual(plus_one_alternative([9]), expected)
        self.assertEqual(plus_one_string_conversion([9]), expected)

    def test_all_nines(self):
        """测试全是9的情况"""
        test_cases = [
            ([9, 9], [1, 0, 0]),
            ([9, 9, 9], [1, 0, 0, 0]),
            ([9, 9, 9, 9], [1, 0, 0, 0, 0]),
        ]
        for digits, expected in test_cases:
            self.assertEqual(plus_one(digits[:]), expected)
            self.assertEqual(plus_one_alternative(digits), expected)
            self.assertEqual(plus_one_string_conversion(digits), expected)

    def test_no_carry(self):
        """测试不需要进位的情况"""
        test_cases = [
            ([1, 2, 3], [1, 2, 4]),
            ([1, 2, 4], [1, 2, 5]),
            ([1, 2, 8], [1, 2, 9]),
            ([1, 0, 0], [1, 0, 1]),
            ([1, 2, 3, 4, 5, 6], [1, 2, 3, 4, 5, 7]),
        ]
        for digits, expected in test_cases:
            self.assertEqual(plus_one(digits[:]), expected)
            self.assertEqual(plus_one_alternative(digits), expected)
            self.assertEqual(plus_one_string_conversion(digits), expected)

    def test_carry_at_end(self):
        """测试最后一位是9需要进位的情况"""
        test_cases = [
            ([1, 2, 9], [1, 3, 0]),
            ([1, 9, 9], [2, 0, 0]),
            ([9, 9, 9], [1, 0, 0, 0]),
            ([1, 2, 3, 9], [1, 2, 4, 0]),
            ([4, 5, 9, 9], [4, 6, 0, 0]),
        ]
        for digits, expected in test_cases:
            self.assertEqual(plus_one(digits[:]), expected)
            self.assertEqual(plus_one_alternative(digits), expected)
            self.assertEqual(plus_one_string_conversion(digits), expected)

    # ---------- 长度测试 ----------

    def test_min_length(self):
        """测试最小长度（1位）"""
        result1 = plus_one([0])
        result2 = plus_one_alternative([0])
        result3 = plus_one_string_conversion([0])
        self.assertEqual(result1, [1])
        self.assertEqual(result2, [1])
        self.assertEqual(result3, [1])

    def test_max_length(self):
        """测试最大长度（100位）"""
        digits = [9] * 100
        expected = [1] + [0] * 100

        result1 = plus_one(digits[:])
        result2 = plus_one_alternative(digits)
        result3 = plus_one_string_conversion(digits)

        self.assertEqual(result1, expected)
        self.assertEqual(result2, expected)
        self.assertEqual(result3, expected)

        self.assertEqual(len(result1), 101)
        self.assertEqual(len(result2), 101)
        self.assertEqual(len(result3), 101)

    # ---------- 一致性测试 ----------

    def test_consistency_all_methods(self):
        """测试三种方法生成的结果是否完全一致"""
        test_cases = [
            [1, 2, 3],
            [9],
            [9, 9, 9],
            [1, 2, 3, 4, 5, 6, 7, 8, 9],
            [1, 0, 0, 0, 0],
            [5, 6, 7, 8, 9],
            [9, 8, 7, 6, 5, 4, 3, 2, 1],
            [1] * 50,
            [9] * 50,
        ]

        for digits in test_cases:
            result1 = plus_one(digits[:])
            result2 = plus_one_alternative(digits)
            result3 = plus_one_string_conversion(digits)

            self.assertEqual(result1, result2, f"不一致: {digits}")
            self.assertEqual(result2, result3, f"不一致: {digits}")
            self.assertEqual(result1, result3, f"不一致: {digits}")

    # ---------- 不修改原数组测试 ----------

    def test_does_not_modify_original(self):
        """测试plus_one_alternative和plus_one_string_conversion是否修改原数组"""
        original = [1, 2, 3]
        original_copy = original[:]

        plus_one_alternative(original)
        self.assertEqual(original, original_copy, "plus_one_alternative 修改了原数组")

        plus_one_string_conversion(original)
        self.assertEqual(
            original, original_copy, "plus_one_string_conversion 修改了原数组"
        )

    def test_plus_one_modifies_original(self):
        """测试plus_one是否修改原数组（应该修改）"""
        original = [1, 2, 3]
        expected_modified = [1, 2, 4]

        plus_one(original)
        self.assertEqual(original, expected_modified, "plus_one 应该修改原数组")

    # ---------- 随机测试 ----------

    def test_random_numbers(self):
        """测试随机数字"""
        import random

        for _ in range(20):
            length = random.randint(1, 10)
            # 生成随机数字，第一位不能为0
            digits = [random.randint(1, 9)] + [
                random.randint(0, 9) for _ in range(length - 1)
            ]

            # 使用字符串转换作为基准（最可靠的方法）
            expected = plus_one_string_conversion(digits)

            self.assertEqual(plus_one(digits[:]), expected)
            self.assertEqual(plus_one_alternative(digits), expected)

    # ---------- 特殊数字测试 ----------

    def test_zero(self):
        """测试0的情况（虽然题目说没有前导零，但0是特殊情况）"""
        # 注意：根据题目，digits不会包含前导零，但[0]是有效的
        self.assertEqual(plus_one([0]), [1])
        self.assertEqual(plus_one_alternative([0]), [1])
        self.assertEqual(plus_one_string_conversion([0]), [1])

    def test_large_number_with_zeros(self):
        """测试包含0的大数字"""
        test_cases = [
            ([1, 0, 0, 0, 0], [1, 0, 0, 0, 1]),
            ([1, 0, 9, 9], [1, 1, 0, 0]),
            ([1, 0, 0, 9, 9], [1, 0, 1, 0, 0]),
            ([9, 0, 9, 9], [9, 1, 0, 0]),
        ]
        for digits, expected in test_cases:
            self.assertEqual(plus_one(digits[:]), expected)
            self.assertEqual(plus_one_alternative(digits), expected)
            self.assertEqual(plus_one_string_conversion(digits), expected)

    # ---------- 类型测试 ----------

    def test_return_type(self):
        """测试返回类型是否正确"""
        result = plus_one([1, 2, 3])
        self.assertIsInstance(result, list)
        self.assertTrue(all(isinstance(x, int) for x in result))

        result = plus_one_alternative([1, 2, 3])
        self.assertIsInstance(result, list)
        self.assertTrue(all(isinstance(x, int) for x in result))

        result = plus_one_string_conversion([1, 2, 3])
        self.assertIsInstance(result, list)
        self.assertTrue(all(isinstance(x, int) for x in result))


# ==================== 性能测试 ====================


def performance_test():
    """性能测试函数"""
    print("\n" + "=" * 60)
    print("性能测试")
    print("=" * 60)

    # 测试各种大小的数组
    sizes = [10, 50, 100, 500, 1000, 5000, 10000]
    functions = [
        ("plus_one", plus_one),
        ("plus_one_alternative", plus_one_alternative),
        ("plus_one_string_conversion", plus_one_string_conversion),
    ]

    for size in sizes:
        digits = [9] * size  # 最坏情况：全部是9
        print(f"\n数组大小: {size}")
        print("-" * 40)

        for name, func in functions:
            # 复制数组避免修改原数组
            test_input = digits[:]

            start_time = time.time()
            result = func(test_input)
            end_time = time.time()

            elapsed = (end_time - start_time) * 1000  # 转换为毫秒
            print(f"  {name:30} : {elapsed:8.3f} ms")

            # 验证结果正确性
            expected_len = size + 1
            if len(result) != expected_len:
                print(f"    ⚠ 结果长度不正确: 期望 {expected_len}, 实际 {len(result)}")


# ==================== 辅助测试函数 ====================


def run_basic_tests():
    """运行基础测试并显示结果"""
    print("\n" + "=" * 60)
    print("基础测试")
    print("=" * 60)

    test_cases = [
        ([1, 2, 3], [1, 2, 4], "示例1"),
        ([4, 3, 2, 1], [4, 3, 2, 2], "示例2"),
        ([9], [1, 0], "示例3"),
        ([1, 2, 9], [1, 3, 0], "进位测试"),
        ([9, 9, 9], [1, 0, 0, 0], "全部进位"),
        ([1, 0, 0, 0, 0], [1, 0, 0, 0, 1], "大数字"),
    ]

    functions = [
        ("plus_one", plus_one),
        ("plus_one_alternative", plus_one_alternative),
        ("plus_one_string_conversion", plus_one_string_conversion),
    ]

    for func_name, func in functions:
        print(f"\n测试函数: {func_name}")
        print("-" * 40)
        all_passed = True

        for digits, expected, description in test_cases:
            # 对plus_one使用副本，因为它会修改原数组
            input_copy = digits[:] if func_name == "plus_one" else digits
            result = func(input_copy)

            if result == expected:
                print(f"  ✓ {description}: {digits} -> {result}")
            else:
                print(f"  ✗ {description}: 期望 {expected}, 实际 {result}")
                all_passed = False

        print(f"  结果: {'全部通过 ✓' if all_passed else '存在失败 ✗'}")


def compare_results():
    """比较三种方法的执行结果"""
    print("\n" + "=" * 60)
    print("方法结果对比")
    print("=" * 60)

    test_cases = [
        [1, 2, 3],
        [9],
        [9, 9, 9],
        [1, 0, 0, 0],
        [5, 6, 7, 8, 9],
        [1] * 20,
        [9] * 20,
    ]

    for digits in test_cases:
        print(f"\n输入: {digits}")
        print("-" * 40)

        # 使用副本避免修改
        r1 = plus_one(digits[:])
        r2 = plus_one_alternative(digits)
        r3 = plus_one_string_conversion(digits)

        print(f"  plus_one                    : {r1}")
        print(f"  plus_one_alternative        : {r2}")
        print(f"  plus_one_string_conversion  : {r3}")
        print(f"  三者一致: {'✓' if r1 == r2 == r3 else '✗'}")


def visualize_process():
    """可视化展示加一过程"""
    print("\n" + "=" * 60)
    print("加一过程可视化")
    print("=" * 60)

    test_cases = [
        [1, 2, 3],
        [1, 2, 9],
        [9, 9, 9],
        [1, 0, 0, 0],
    ]

    for digits in test_cases:
        print(f"\n原数组: {digits}")

        # 使用plus_one（会修改原数组）
        copy = digits[:]
        result = plus_one(copy)

        # 显示中间步骤
        print(f"加一后 : {result}")

        # 显示过程
        carry = 1
        temp = digits[:]
        steps = []
        for i in range(len(temp) - 1, -1, -1):
            total = temp[i] + carry
            new_digit = total % 10
            carry = total // 10
            temp[i] = new_digit
            steps.append(f"  步骤 {len(temp) - 1 - i}: {temp[:]} (进位={carry})")

        if carry > 0:
            steps.append(f"  最终: {[carry] + temp[:]} (新增最高位)")

        for step in steps:
            print(step)


# ==================== 主程序 ====================

if __name__ == "__main__":
    # 运行所有测试
    print("=" * 60)
    print("加一函数完整测试套件")
    print("=" * 60)

    # 1. 运行基础测试
    run_basic_tests()

    # 2. 对比三种方法
    compare_results()

    # 3. 可视化展示
    visualize_process()

    # 4. 性能测试
    performance_test()

    # 5. 运行单元测试
    print("\n" + "=" * 60)
    print("运行单元测试")
    print("=" * 60)
    unittest.main(argv=[""], exit=False, verbosity=2)

    # 6. 额外的一致性测试
    print("\n" + "=" * 60)
    print("一致性检查 (随机测试)")
    print("=" * 60)
    import random

    all_consistent = True
    for i in range(50):
        length = random.randint(1, 20)
        digits = [random.randint(1, 9)] + [
            random.randint(0, 9) for _ in range(length - 1)
        ]

        r1 = plus_one(digits[:])
        r2 = plus_one_alternative(digits)
        r3 = plus_one_string_conversion(digits)

        if not (r1 == r2 == r3):
            print(f"  ✗ 不一致: {digits}")
            print(f"    r1={r1}, r2={r2}, r3={r3}")
            all_consistent = False
            break

    if all_consistent:
        print("  ✓ 所有随机测试一致")

    print("\n" + "=" * 60)
    print("所有测试完成！")
    print("=" * 60)
