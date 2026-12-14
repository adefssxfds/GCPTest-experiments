import unittest


# 将你的源代码类放在这里（或者通过 import 引入）
class Solution(object):
    def longestValidParentheses(self, s):
        stack, result = [-1], 0

        for index in range(len(s)):
            if s[index] == "(":
                stack.append(index)
            else:
                currIndex = stack.pop()
                if currIndex == -1:
                    stack.append(index)
                else:
                    result = max(result, index - currIndex + 1)
        return result


class TestLongestValidParentheses(unittest.TestCase):
    def setUp(self):
        self.solution = Solution()

    def test_example_1(self):
        """测试示例 1: '(()'"""
        s = "(()"
        expected = 2
        self.assertEqual(self.solution.longestValidParentheses(s), expected)

    def test_example_2(self):
        """测试示例 2: ')()())'"""
        s = ")()())"
        expected = 4
        self.assertEqual(self.solution.longestValidParentheses(s), expected)

    def test_example_3(self):
        """测试示例 3: 空字符串"""
        s = ""
        expected = 0
        self.assertEqual(self.solution.longestValidParentheses(s), expected)

    def test_all_valid(self):
        """测试: 完全有效的括号字符串"""
        s = "()()()"
        expected = 6
        self.assertEqual(self.solution.longestValidParentheses(s), expected)

    def test_nested_valid(self):
        """测试: 嵌套的有效括号"""
        s = "((()))"
        expected = 6
        self.assertEqual(self.solution.longestValidParentheses(s), expected)

    def test_mixed_valid(self):
        """测试: 混合嵌套与连续的有效括号"""
        s = "(()())"
        expected = 6
        self.assertEqual(self.solution.longestValidParentheses(s), expected)

    def test_consecutive_right_parentheses(self):
        """测试: 连续的右括号 (验证栈底重置逻辑)"""
        s = ")))()"
        expected = 2
        self.assertEqual(self.solution.longestValidParentheses(s), expected)

    def test_all_left_parentheses(self):
        """测试: 全为左括号"""
        s = "(((("
        expected = 0
        self.assertEqual(self.solution.longestValidParentheses(s), expected)

    def test_no_valid_substring(self):
        """测试: 没有有效子串"""
        s = ")("
        expected = 0
        self.assertEqual(self.solution.longestValidParentheses(s), expected)

    def test_complex_mixed(self):
        """测试: 复杂的混合情况"""
        s = "()(()"
        expected = 2  # 最长有效子串是开头的 "()"
        self.assertEqual(self.solution.longestValidParentheses(s), expected)


if __name__ == "__main__":
    unittest.main()
