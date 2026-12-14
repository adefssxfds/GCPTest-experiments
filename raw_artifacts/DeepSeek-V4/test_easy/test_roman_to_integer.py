import unittest
from typing import Dict


# 这里复制您提供的所有实现函数
def roman_to_int(s: str) -> int:
    roman_values = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}

    result = 0
    i = 0

    while i < len(s):
        if i + 1 < len(s) and roman_values[s[i]] < roman_values[s[i + 1]]:
            result += roman_values[s[i + 1]] - roman_values[s[i]]
            i += 2
        else:
            result += roman_values[s[i]]
            i += 1

    return result


def roman_to_int_with_pairs(s: str) -> int:
    single_chars = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}

    subtraction_pairs = {"IV": 4, "IX": 9, "XL": 40, "XC": 90, "CD": 400, "CM": 900}

    result = 0
    i = 0

    while i < len(s):
        if i + 1 < len(s) and s[i : i + 2] in subtraction_pairs:
            result += subtraction_pairs[s[i : i + 2]]
            i += 2
        else:
            result += single_chars[s[i]]
            i += 1

    return result


def roman_to_int_reverse(s: str) -> int:
    roman_values = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}

    result = 0
    prev_value = 0
    for i in range(len(s) - 1, -1, -1):
        current_value = roman_values[s[i]]

        if current_value < prev_value:
            result -= current_value
        else:
            result += current_value

        prev_value = current_value

    return result


def roman_to_int_sum_and_subtract(s: str) -> int:
    roman_values = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}
    total = sum(roman_values[char] for char in s)
    for i in range(len(s) - 1):
        if roman_values[s[i]] < roman_values[s[i + 1]]:
            total -= 2 * roman_values[s[i]]

    return total


def roman_to_int_state_machine(s: str) -> int:
    roman_values = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}
    subtraction_rules = {"I": {"V", "X"}, "X": {"L", "C"}, "C": {"D", "M"}}

    result = 0
    prev_char = None

    for char in s:
        current_value = roman_values[char]
        if (
            prev_char
            and prev_char in subtraction_rules
            and char in subtraction_rules[prev_char]
        ):
            result = (
                result
                - roman_values[prev_char]
                + (current_value - roman_values[prev_char])
            )
        else:
            result += current_value

        prev_char = char

    return result


class TestRomanToInt(unittest.TestCase):
    """测试罗马数字转整数功能"""

    def test_single_symbols(self):
        """测试单个罗马数字符号"""
        test_cases = [
            ("I", 1),
            ("V", 5),
            ("X", 10),
            ("L", 50),
            ("C", 100),
            ("D", 500),
            ("M", 1000),
        ]

        for roman, expected in test_cases:
            with self.subTest(roman=roman):
                self.assertEqual(roman_to_int(roman), expected)
                self.assertEqual(roman_to_int_with_pairs(roman), expected)
                self.assertEqual(roman_to_int_reverse(roman), expected)
                self.assertEqual(roman_to_int_sum_and_subtract(roman), expected)
                self.assertEqual(roman_to_int_state_machine(roman), expected)

    def test_basic_numbers(self):
        """测试基本数字"""
        test_cases = [
            ("III", 3),
            ("IV", 4),
            ("V", 5),
            ("VI", 6),
            ("IX", 9),
            ("X", 10),
            ("XI", 11),
            ("XII", 12),
            ("XIII", 13),
            ("XIV", 14),
            ("XV", 15),
            ("XVI", 16),
            ("XVII", 17),
            ("XVIII", 18),
            ("XIX", 19),
            ("XX", 20),
            ("XXI", 21),
            ("XXII", 22),
            ("XXIII", 23),
            ("XXIV", 24),
            ("XXV", 25),
            ("XXVI", 26),
            ("XXVII", 27),
            ("XXVIII", 28),
            ("XXIX", 29),
            ("XXX", 30),
        ]

        for roman, expected in test_cases:
            with self.subTest(roman=roman):
                self.assertEqual(roman_to_int(roman), expected)
                self.assertEqual(roman_to_int_with_pairs(roman), expected)
                self.assertEqual(roman_to_int_reverse(roman), expected)
                self.assertEqual(roman_to_int_sum_and_subtract(roman), expected)
                self.assertEqual(roman_to_int_state_machine(roman), expected)

    def test_subtraction_cases(self):
        """测试减法规则"""
        test_cases = [
            ("IV", 4),
            ("IX", 9),
            ("XL", 40),
            ("XC", 90),
            ("CD", 400),
            ("CM", 900),
            ("XIV", 14),
            ("XIX", 19),
            ("XLII", 42),
            ("XCIV", 94),
            ("CDX", 410),
            ("CMX", 910),
        ]

        for roman, expected in test_cases:
            with self.subTest(roman=roman):
                self.assertEqual(roman_to_int(roman), expected)
                self.assertEqual(roman_to_int_with_pairs(roman), expected)
                self.assertEqual(roman_to_int_reverse(roman), expected)
                self.assertEqual(roman_to_int_sum_and_subtract(roman), expected)
                self.assertEqual(roman_to_int_state_machine(roman), expected)

    def test_examples_from_problem(self):
        """测试题目中的示例"""
        test_cases = [
            ("III", 3),
            ("LVIII", 58),
            ("MCMXCIV", 1994),  # 注意：题目示例3是"MCMXC"输出1994，但更完整的示例
        ]

        for roman, expected in test_cases:
            with self.subTest(roman=roman):
                self.assertEqual(roman_to_int(roman), expected)
                self.assertEqual(roman_to_int_with_pairs(roman), expected)
                self.assertEqual(roman_to_int_reverse(roman), expected)
                self.assertEqual(roman_to_int_sum_and_subtract(roman), expected)
                self.assertEqual(roman_to_int_state_machine(roman), expected)

    def test_edge_cases(self):
        """测试边界情况"""
        test_cases = [
            ("I", 1),
            ("MMMCMXCIX", 3999),  # 最大有效值
            ("CDXLIV", 444),
            ("CMLXXXIV", 984),
            ("MMXXIII", 2023),
            ("MCMXC", 1990),
            ("MMXXIV", 2024),
            ("DCCCXC", 890),
        ]

        for roman, expected in test_cases:
            with self.subTest(roman=roman):
                self.assertEqual(roman_to_int(roman), expected)
                self.assertEqual(roman_to_int_with_pairs(roman), expected)
                self.assertEqual(roman_to_int_reverse(roman), expected)
                self.assertEqual(roman_to_int_sum_and_subtract(roman), expected)
                self.assertEqual(roman_to_int_state_machine(roman), expected)

    def test_complex_numbers(self):
        """测试复杂数字"""
        test_cases = [
            ("MCMXCIV", 1994),  # M + CM + XC + IV
            ("MMXIV", 2014),  # MM + X + IV
            ("MMXVIII", 2018),  # MM + X + VIII
            ("MMXXI", 2021),  # MM + XX + I
            ("MMXXII", 2022),  # MM + XX + II
            ("MMXXIII", 2023),  # MM + XX + III
            ("MMXXIV", 2024),  # MM + XX + IV
            ("MMXXV", 2025),  # MM + XX + V
        ]

        for roman, expected in test_cases:
            with self.subTest(roman=roman):
                self.assertEqual(roman_to_int(roman), expected)
                self.assertEqual(roman_to_int_with_pairs(roman), expected)
                self.assertEqual(roman_to_int_reverse(roman), expected)
                self.assertEqual(roman_to_int_sum_and_subtract(roman), expected)
                self.assertEqual(roman_to_int_state_machine(roman), expected)

    def test_all_implementations_consistent(self):
        """测试所有实现对于随机数字的一致性"""
        import random

        # 生成一些随机罗马数字进行测试
        test_cases = [
            ("I", 1),
            ("II", 2),
            ("III", 3),
            ("IV", 4),
            ("V", 5),
            ("VI", 6),
            ("VII", 7),
            ("VIII", 8),
            ("IX", 9),
            ("X", 10),
            ("XI", 11),
            ("XII", 12),
            ("XIII", 13),
            ("XIV", 14),
            ("XV", 15),
            ("XVI", 16),
            ("XVII", 17),
            ("XVIII", 18),
            ("XIX", 19),
            ("XX", 20),
            ("XXI", 21),
            ("XXII", 22),
            ("XXIII", 23),
            ("XXIV", 24),
            ("XXV", 25),
            ("XXVI", 26),
            ("XXVII", 27),
            ("XXVIII", 28),
            ("XXIX", 29),
            ("XXX", 30),
            ("XXXI", 31),
            ("XXXII", 32),
            ("XXXIII", 33),
            ("XXXIV", 34),
            ("XXXV", 35),
            ("XXXVI", 36),
            ("XXXVII", 37),
            ("XXXVIII", 38),
            ("XXXIX", 39),
            ("XL", 40),
            ("XLI", 41),
            ("XLII", 42),
            ("XLIII", 43),
            ("XLIV", 44),
            ("XLV", 45),
            ("XLVI", 46),
            ("XLVII", 47),
            ("XLVIII", 48),
            ("XLIX", 49),
            ("L", 50),
        ]

        for roman, expected in test_cases:
            with self.subTest(roman=roman):
                result1 = roman_to_int(roman)
                result2 = roman_to_int_with_pairs(roman)
                result3 = roman_to_int_reverse(roman)
                result4 = roman_to_int_sum_and_subtract(roman)
                result5 = roman_to_int_state_machine(roman)

                self.assertEqual(result1, expected)
                self.assertEqual(result2, expected)
                self.assertEqual(result3, expected)
                self.assertEqual(result4, expected)
                self.assertEqual(result5, expected)


class TestRomanToIntValidation(unittest.TestCase):
    """测试输入验证（由于约束保证输入有效，这里只测试类型）"""

    def test_string_input(self):
        """测试字符串输入"""
        self.assertIsInstance(roman_to_int("I"), int)
        self.assertIsInstance(roman_to_int_with_pairs("I"), int)
        self.assertIsInstance(roman_to_int_reverse("I"), int)
        self.assertIsInstance(roman_to_int_sum_and_subtract("I"), int)
        self.assertIsInstance(roman_to_int_state_machine("I"), int)

    def test_empty_string(self):
        """测试空字符串（虽然约束不允许，但测试鲁棒性）"""
        # 空字符串不是有效输入，但我们的实现应该能处理
        self.assertEqual(roman_to_int(""), 0)
        self.assertEqual(roman_to_int_with_pairs(""), 0)
        self.assertEqual(roman_to_int_reverse(""), 0)
        self.assertEqual(roman_to_int_sum_and_subtract(""), 0)
        self.assertEqual(roman_to_int_state_machine(""), 0)


if __name__ == "__main__":
    # 运行所有测试
    unittest.main(verbosity=2)
