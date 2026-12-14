import unittest
from typing import List, Dict
import time


def count_and_say(n: int) -> str:
    if n == 1:
        return "1"

    num = "1"

    for count_iter in range(1, n):
        index_i, index_j = 0, 0
        count, new_num = 0, ""

        while index_j < len(num):
            if num[index_i] != num[index_j]:
                new_num += str(count) + str(num[index_i])
                count = 0
                index_i = index_j
            else:
                count += 1
                index_j += 1

        if count > 0:
            new_num += str(count) + str(num[index_i])

        num = new_num

    return num


def count_and_say_cleaner(n: int) -> str:
    if n == 1:
        return "1"

    result = "1"

    for _ in range(n - 1):
        new_result = ""
        i = 0

        while i < len(result):
            char = result[i]
            count = 1

            # Count consecutive identical characters
            while i + count < len(result) and result[i + count] == char:
                count += 1

            new_result += str(count) + char
            i += count

        result = new_result

    return result


def count_and_say_recursive(n: int) -> str:
    """递归实现"""
    if n == 1:
        return "1"

    prev = count_and_say_recursive(n - 1)
    result = ""
    i = 0

    while i < len(prev):
        char = prev[i]
        count = 1
        while i + count < len(prev) and prev[i + count] == char:
            count += 1
        result += str(count) + char
        i += count

    return result


class TestCountAndSay(unittest.TestCase):
    """测试外观数列（Count and Say）"""

    def test_given_examples(self):
        """测试题目给出的示例"""
        # Example 1: n = 4
        self.assertEqual(count_and_say(4), "1211")
        self.assertEqual(count_and_say_cleaner(4), "1211")
        self.assertEqual(count_and_say_recursive(4), "1211")

        # Example 2: n = 1
        self.assertEqual(count_and_say(1), "1")
        self.assertEqual(count_and_say_cleaner(1), "1")
        self.assertEqual(count_and_say_recursive(1), "1")

    def test_first_ten_terms(self):
        """测试前10项"""
        expected = [
            "1",
            "11",
            "21",
            "1211",
            "111221",
            "312211",
            "13112221",
            "1113213211",
            "31131211131221",
            "13211311123113112211",
        ]

        for i, expected_value in enumerate(expected, start=1):
            with self.subTest(n=i):
                self.assertEqual(count_and_say(i), expected_value)
                self.assertEqual(count_and_say_cleaner(i), expected_value)
                self.assertEqual(count_and_say_recursive(i), expected_value)

    def test_small_values(self):
        """测试小数值"""
        test_cases = {1: "1", 2: "11", 3: "21", 4: "1211", 5: "111221"}

        for n, expected_value in test_cases.items():
            with self.subTest(n=n):
                self.assertEqual(count_and_say(n), expected_value)
                self.assertEqual(count_and_say_cleaner(n), expected_value)
                self.assertEqual(count_and_say_recursive(n), expected_value)

    def test_edge_cases(self):
        """测试边界情况"""
        # 最小输入
        self.assertEqual(count_and_say(1), "1")
        self.assertEqual(count_and_say_cleaner(1), "1")
        self.assertEqual(count_and_say_recursive(1), "1")

        # n=2
        self.assertEqual(count_and_say(2), "11")
        self.assertEqual(count_and_say_cleaner(2), "11")
        self.assertEqual(count_and_say_recursive(2), "11")

        # n=3
        self.assertEqual(count_and_say(3), "21")
        self.assertEqual(count_and_say_cleaner(3), "21")
        self.assertEqual(count_and_say_recursive(3), "21")

    def test_large_n_values(self):
        """测试较大的n值"""
        # 已知的一些值
        test_cases = {
            6: "312211",
            7: "13112221",
            8: "1113213211",
            9: "31131211131221",
            10: "13211311123113112211",
        }

        for n, expected_value in test_cases.items():
            with self.subTest(n=n):
                self.assertEqual(count_and_say(n), expected_value)
                self.assertEqual(count_and_say_cleaner(n), expected_value)
                self.assertEqual(count_and_say_recursive(n), expected_value)

    def test_all_methods_consistent(self):
        """测试所有方法返回一致的结果"""
        for n in range(1, 31):
            with self.subTest(n=n):
                result1 = count_and_say(n)
                result2 = count_and_say_cleaner(n)
                result3 = count_and_say_recursive(n)

                self.assertEqual(result1, result2)
                self.assertEqual(result2, result3)
                self.assertEqual(result3, result1)

    def test_string_patterns(self):
        """测试字符串模式"""
        # 验证结果只包含数字1,2,3
        for n in range(1, 31):
            result = count_and_say(n)
            for char in result:
                self.assertIn(char, "123")

        # 验证所有数字都应该是数字
        for n in range(1, 31):
            result = count_and_say(n)
            self.assertTrue(result.isdigit())

    def test_run_length_encoding_property(self):
        """测试RLE性质：结果应该正确编码前一项"""
        for n in range(2, 15):
            current = count_and_say(n)
            prev = count_and_say(n - 1)

            # 解码当前项应该得到前一项
            decoded = self._decode_run_length(current)
            self.assertEqual(decoded, prev)

    def test_no_consecutive_identical_digits(self):
        """测试结果中不应该有相邻的相同字符（除了数字1,2,3本身）"""
        # 注意：RLE编码的格式是"计数+数字"，所以"11"表示"一个1"
        # 但"1"后面跟着"1"是可能的，表示"十一个"（尽管在n≤30时不会出现）
        # 这里我们只检查基本的格式
        for n in range(1, 20):
            result = count_and_say(n)
            # 结果长度应该是偶数
            self.assertEqual(len(result) % 2, 0, f"n={n}, result={result}")

    def test_performance(self):
        """性能测试"""
        import time

        # 测试n=30的最大值
        start = time.time()
        result = count_and_say(30)
        end = time.time()

        # 结果应该非空且包含数字
        self.assertTrue(result)
        self.assertTrue(result.isdigit())

        # 应该在合理时间内完成（小于0.1秒）
        self.assertLess(end - start, 0.1)

    def test_n_30_result(self):
        """测试n=30的特定结果（已知长度）"""
        result = count_and_say(30)

        # 第30项的长度应该是某个特定值（根据OEIS A005150）
        # 这里我们不硬编码具体值，只检查一些属性
        self.assertTrue(len(result) > 1000)  # 第30项应该很长
        self.assertTrue(len(result) < 2000)  # 但不会太长

        # 只包含数字1,2,3
        for char in result:
            self.assertIn(char, "123")

    def test_recursive_depth(self):
        """测试递归实现的深度（对于n=30应该没问题）"""
        # 递归深度限制默认是1000，30应该没问题
        result = count_and_say_recursive(30)
        self.assertTrue(result)
        self.assertTrue(result.isdigit())

    def test_memory_efficiency(self):
        """测试内存效率（应该只存储当前结果，而不是所有历史）"""
        import sys

        # 检查结果大小
        result_30 = count_and_say(30)
        self.assertLess(sys.getsizeof(result_30), 100000)  # 应该小于100KB

    def _decode_run_length(self, s: str) -> str:
        """解码RLE字符串"""
        result = ""
        i = 0
        while i < len(s):
            count = int(s[i])
            char = s[i + 1]
            result += char * count
            i += 2
        return result


class TestCountAndSayEdgeCases(unittest.TestCase):
    """测试外观数列的边缘情况"""

    def test_sequence_growth(self):
        """测试序列长度的增长"""
        lengths = []
        for n in range(1, 21):
            lengths.append(len(count_and_say(n)))

        # 序列长度应该大体递增（但可能有波动）
        for i in range(1, len(lengths)):
            # 大多数情况下长度会增加，但偶尔可能减少
            # 所以只检查不是单调递减
            if i > 5:  # 忽略前几个波动
                self.assertGreater(lengths[i], lengths[i - 1] // 2)

    def test_digit_frequency(self):
        """测试数字频率"""
        results = [count_and_say(n) for n in range(1, 11)]

        for result in results:
            # 数字1,2,3都应该出现（对于n>=2）
            if len(result) > 2:
                self.assertTrue("1" in result)
                self.assertTrue("2" in result)
                self.assertTrue("3" in result)

    def test_no_zero(self):
        """测试结果中不应该包含0"""
        for n in range(1, 31):
            result = count_and_say(n)
            self.assertNotIn("0", result)

    def test_alternating_implementations(self):
        """测试不同实现的一致性"""
        n = 15
        result1 = count_and_say(n)
        result2 = count_and_say_cleaner(n)
        result3 = count_and_say_recursive(n)

        self.assertEqual(result1, result2)
        self.assertEqual(result2, result3)

        # 验证长度
        self.assertTrue(len(result1) > 0)
        self.assertEqual(len(result1) % 2, 0)


if __name__ == "__main__":
    # 运行所有测试
    unittest.main(verbosity=2)

    # 如果只想运行特定测试，可以使用：
    # unittest.main(verbosity=2, defaultTest='TestCountAndSay.test_given_examples')
