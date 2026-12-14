import unittest


# ================= 你的原始代码部分 =================
class Solution(object):
    def isNumber(self, s):
        s = s.strip()
        try:
            # 注意：Python 的 float() 可以解析 "inf" 和 "nan"，
            # 但 LeetCode 题目要求它们不是有效数字。
            # 这里保留你的原始逻辑，但在测试中会验证这些边界。
            if isinstance(float(s), float) or isinstance(int(s), int):
                return True
        except Exception as e:
            return False


# ================================================


# ================= 测试代码部分 =================
class TestValidNumber(unittest.TestCase):
    def setUp(self):
        self.solution = Solution()

    def test_valid_numbers(self):
        """测试题目中给出的所有合法数字"""
        valid_cases = [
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
        ]
        for case in valid_cases:
            with self.subTest(case=case):
                self.assertTrue(
                    self.solution.isNumber(case), f"'{case}' should be valid"
                )

    def test_invalid_numbers(self):
        """测试题目中给出的所有非法数字"""
        invalid_cases = ["abc", "1a", "1e", "e3", "99e2.5", "--6", "-+3", "95a54e53"]
        for case in invalid_cases:
            with self.subTest(case=case):
                self.assertFalse(
                    self.solution.isNumber(case), f"'{case}' should be invalid"
                )

    def test_whitespace_handling(self):
        """测试前后带有空格的情况"""
        self.assertTrue(self.solution.isNumber("  2  "))
        self.assertTrue(self.solution.isNumber("  -0.1  "))
        self.assertFalse(self.solution.isNumber("  1a  "))

    def test_python_specific_floats(self):
        """
        测试 Python float() 支持但题目不允许的特殊值。
        注意：如果你使用 float(s) 作为解法，这两个测试大概率会失败。
        这证明了在算法题中，使用语言内置转换函数存在风险。
        """
        self.assertFalse(self.solution.isNumber("inf"))
        self.assertFalse(self.solution.isNumber("-inf"))
        self.assertFalse(self.solution.isNumber("nan"))

    def test_edge_cases(self):
        """测试各种极端边界条件"""
        # 只有符号或点
        self.assertFalse(self.solution.isNumber("+"))
        self.assertFalse(self.solution.isNumber("-"))
        self.assertFalse(self.solution.isNumber("."))
        self.assertFalse(self.solution.isNumber("+."))

        # 只有 e 或 E
        self.assertFalse(self.solution.isNumber("e"))
        self.assertFalse(self.solution.isNumber("E"))

        # 小数点前没有数字，且 e 后面没有数字
        self.assertFalse(self.solution.isNumber(".e1"))
        self.assertFalse(self.solution.isNumber("1.e"))

        # 纯空格或空字符串
        self.assertFalse(self.solution.isNumber("   "))
        self.assertFalse(self.solution.isNumber(""))


if __name__ == "__main__":
    unittest.main(verbosity=2)
