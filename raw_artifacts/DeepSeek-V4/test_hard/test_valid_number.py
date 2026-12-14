import unittest


class Solution(object):
    def isNumber(self, s):
        s = s.strip()
        try:
            if isinstance(float(s), float) or isinstance(int(s), int):
                return True
        except Exception as e:
            return False


class TestValidNumber(unittest.TestCase):
    def test_valid_numbers(self):
        """测试所有有效的数字"""
        solution = Solution()
        valid_numbers = [
            "2",
            "0089",
            "-0.1",
            "+3.14",
            "4.",
            "-.9",
            "2e10",
            "-90E3",
            "3e+7",
            "+6e-1",
            "53.5e93",
            "-123.456e789",
            ".1",
            "1.",
            "1e10",
            "+1",
            "-1",
            "0",
            "0.0",
            "+0.0",
            "-0.0",
            "1.2e3",
            "1.2E3",
            "1e+3",
            "1e-3",
            "1.2e+3",
            "1.2e-3",
            ".1e2",
            "1.e2",
        ]
        for num in valid_numbers:
            with self.subTest(num=num):
                self.assertTrue(solution.isNumber(num), f"{num} should be valid")

    def test_invalid_numbers(self):
        """测试所有无效的数字"""
        solution = Solution()
        invalid_numbers = [
            "abc",
            "1a",
            "1e",
            "e3",
            "99e2.5",
            "--6",
            "-+3",
            "95a54e53",
            ".",
            "e",
            "E",
            "+",
            "-",
            "+.",
            "-.",
            "1e",
            "e1",
            "1e.",
            ".e1",
            "1.2.3",
            "1e1e1",
            "1e1.5",
            "1e+",
            "1e-",
            "+e1",
            "-e1",
            "1e1e",
            " ",
            "",
            "  ",
            "1 ",
            " 1",
            "1 2",
            "1e 2",
        ]
        for num in invalid_numbers:
            with self.subTest(num=num):
                self.assertFalse(solution.isNumber(num), f"{num} should be invalid")

    def test_numbers_with_whitespace(self):
        """测试带空格的数字"""
        solution = Solution()
        # 有效的带空格数字
        valid_with_spaces = [" 2 ", " 2", "2 ", " 2.5 ", " +3.14 ", " -90E3 "]
        for num in valid_with_spaces:
            with self.subTest(num=num):
                self.assertTrue(solution.isNumber(num), f"{num} should be valid")

        # 无效的带空格数字
        invalid_with_spaces = [" 1 2 ", " 1 e 2 ", " 1 . 2 "]
        for num in invalid_with_spaces:
            with self.subTest(num=num):
                self.assertFalse(solution.isNumber(num), f"{num} should be invalid")

    def test_decimal_formats(self):
        """测试各种小数格式"""
        solution = Solution()
        # 有效的小数格式
        valid_decimals = [
            "1.",
            ".1",
            "1.2",
            "+1.",
            "-.1",
            "+.1",
            "-.1",
            "0.0",
            "000.000",
            ".000",
            "000.",
        ]
        for num in valid_decimals:
            with self.subTest(num=num):
                self.assertTrue(solution.isNumber(num), f"{num} should be valid")

        # 无效的小数格式
        invalid_decimals = [".", "+.", "-.", "..", "1..", "..1"]
        for num in invalid_decimals:
            with self.subTest(num=num):
                self.assertFalse(solution.isNumber(num), f"{num} should be invalid")

    def test_scientific_notation(self):
        """测试科学计数法"""
        solution = Solution()
        # 有效的科学计数法
        valid_scientific = [
            "1e10",
            "1e+10",
            "1e-10",
            "1E10",
            "1E+10",
            "1E-10",
            ".1e10",
            "1.e10",
            "1.2e3",
            "+1.2e3",
            "-1.2e3",
            "1.2e+3",
            "1.2e-3",
            "1.2E+3",
            "1.2E-3",
            "1e10",
            "1e+10",
            "1e-10",
        ]
        for num in valid_scientific:
            with self.subTest(num=num):
                self.assertTrue(solution.isNumber(num), f"{num} should be valid")

        # 无效的科学计数法
        invalid_scientific = [
            "1e",
            "e1",
            "1e.",
            ".e1",
            "1e1.5",
            "1e1e1",
            "1e+",
            "1e-",
            "+e1",
            "-e1",
            "1e1e",
            "1e 2",
        ]
        for num in invalid_scientific:
            with self.subTest(num=num):
                self.assertFalse(solution.isNumber(num), f"{num} should be invalid")

    def test_sign_handling(self):
        """测试正负号处理"""
        solution = Solution()
        # 带符号的有效数字
        valid_with_sign = [
            "+1",
            "-1",
            "+1.2",
            "-1.2",
            "+.1",
            "-.1",
            "+1e10",
            "-1e10",
            "+1e+10",
            "-1e-10",
        ]
        for num in valid_with_sign:
            with self.subTest(num=num):
                self.assertTrue(solution.isNumber(num), f"{num} should be valid")

        # 带符号的无效数字
        invalid_with_sign = [
            "+",
            "-",
            "+.",
            "-.",
            "+e",
            "-e",
            "+.",
            "-.",
            "++1",
            "--1",
            "+-1",
            "-+1",
            "1+",
            "1-",
        ]
        for num in invalid_with_sign:
            with self.subTest(num=num):
                self.assertFalse(solution.isNumber(num), f"{num} should be invalid")

    def test_edge_cases(self):
        """测试边界情况"""
        solution = Solution()
        # 边界值
        edge_cases = [
            "0",
            "0.0",
            "0e0",
            "000",
            "000.000",
            "000e000",
            "2.2250738585072014e-308",  # 最小正数
            "1.7976931348623157e+308",  # 最大正数
        ]
        for num in edge_cases:
            with self.subTest(num=num):
                self.assertTrue(solution.isNumber(num), f"{num} should be valid")

    def test_zero_and_negative_zero(self):
        """测试0和-0"""
        solution = Solution()
        self.assertTrue(solution.isNumber("0"))
        self.assertTrue(solution.isNumber("-0"))
        self.assertTrue(solution.isNumber("+0"))
        self.assertTrue(solution.isNumber("0.0"))
        self.assertTrue(solution.isNumber("-0.0"))
        self.assertTrue(solution.isNumber("+0.0"))

    def test_large_numbers(self):
        """测试大数字"""
        solution = Solution()
        large_numbers = [
            "12345678901234567890",
            "12345678901234567890.1234567890",
            "12345678901234567890e1234567890",
            "-12345678901234567890",
            "+12345678901234567890",
        ]
        for num in large_numbers:
            with self.subTest(num=num):
                self.assertTrue(solution.isNumber(num), f"{num} should be valid")

    def test_very_small_numbers(self):
        """测试非常小的数字"""
        solution = Solution()
        small_numbers = ["0.0000000001", "1e-100", ".0000000001", "0.0000000001e-100"]
        for num in small_numbers:
            with self.subTest(num=num):
                self.assertTrue(solution.isNumber(num), f"{num} should be valid")

    def test_invalid_characters(self):
        """测试无效字符"""
        solution = Solution()
        invalid_chars = [
            "abc",
            "1a",
            "a1",
            "1.2.3",
            "1e1.2.3",
            "1e1e1",
            "1 2",
            "1,2",
            "1/2",
            "1.2.3.4",
            "1e1.5.6",
            "1e+1.5",
            "1e-1.5",
            "1.2e3.4",
            "1e2e3",
            "1.2.3e4",
        ]
        for num in invalid_chars:
            with self.subTest(num=num):
                self.assertFalse(solution.isNumber(num), f"{num} should be invalid")

    def test_special_values(self):
        """测试特殊值（如infinity, nan等）"""
        solution = Solution()
        # 这些在Python中可能是有效的float，但根据题目要求不是有效数字
        special_values = ["inf", "INF", "Infinity", "NaN", "nan", "NAN"]
        for num in special_values:
            with self.subTest(num=num):
                # 根据题目要求，这些应该是无效的
                self.assertFalse(solution.isNumber(num), f"{num} should be invalid")

    def test_multiple_leading_zeros(self):
        """测试多个前导零"""
        solution = Solution()
        multiple_zeros = ["00001", "00001.00002", "00001e00002"]
        for num in multiple_zeros:
            with self.subTest(num=num):
                self.assertTrue(solution.isNumber(num), f"{num} should be valid")

    def test_underscore_not_allowed(self):
        """测试不允许下划线"""
        solution = Solution()
        self.assertFalse(solution.isNumber("1_000"))
        self.assertFalse(solution.isNumber("1.0_0"))
        self.assertFalse(solution.isNumber("1e1_0"))

    def test_empty_string(self):
        """测试空字符串"""
        solution = Solution()
        self.assertFalse(solution.isNumber(""))
        self.assertFalse(solution.isNumber(" "))
        self.assertFalse(solution.isNumber("\n"))
        self.assertFalse(solution.isNumber("\t"))

    def test_whitespace_only(self):
        """测试只有空白字符"""
        solution = Solution()
        self.assertFalse(solution.isNumber("   "))
        self.assertFalse(solution.isNumber("\n\n"))
        self.assertFalse(solution.isNumber("\t\t"))

    def test_unicode_characters(self):
        """测试Unicode字符"""
        solution = Solution()
        self.assertFalse(solution.isNumber("１"))  # 全角数字
        self.assertFalse(solution.isNumber("①"))
        self.assertFalse(solution.isNumber("²"))

    def test_performance_with_large_input(self):
        """测试大输入的性能"""
        solution = Solution()
        # 创建一个大字符串（10000个字符）
        large_valid = "1" + "0" * 10000 + ".1" + "0" * 10000 + "e" + "1" + "0" * 10000
        # 只测试前100个字符，避免太慢
        self.assertTrue(solution.isNumber("1" + "0" * 100 + ".1" + "0" * 100 + "e1"))

        # 测试一个大无效字符串
        large_invalid = "1" + "a" * 10000
        self.assertFalse(solution.isNumber("1" + "a" * 100))


if __name__ == "__main__":
    unittest.main()
