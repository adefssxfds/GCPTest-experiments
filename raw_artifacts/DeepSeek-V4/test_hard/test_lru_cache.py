import unittest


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
    def test_example1(self):
        """测试示例1: (()"""
        solution = Solution()
        s = "(()"
        expected = 2
        self.assertEqual(solution.longestValidParentheses(s), expected)

    def test_example2(self):
        """测试示例2: )()())"""
        solution = Solution()
        s = ")()())"
        expected = 4
        self.assertEqual(solution.longestValidParentheses(s), expected)

    def test_example3(self):
        """测试示例3: 空字符串"""
        solution = Solution()
        s = ""
        expected = 0
        self.assertEqual(solution.longestValidParentheses(s), expected)

    def test_single_open(self):
        """测试单个左括号"""
        solution = Solution()
        s = "("
        expected = 0
        self.assertEqual(solution.longestValidParentheses(s), expected)

    def test_single_close(self):
        """测试单个右括号"""
        solution = Solution()
        s = ")"
        expected = 0
        self.assertEqual(solution.longestValidParentheses(s), expected)

    def test_simple_pair(self):
        """测试简单的一对括号"""
        solution = Solution()
        s = "()"
        expected = 2
        self.assertEqual(solution.longestValidParentheses(s), expected)

    def test_nested_parentheses(self):
        """测试嵌套括号"""
        solution = Solution()
        s = "(())"
        expected = 4
        self.assertEqual(solution.longestValidParentheses(s), expected)

    def test_consecutive_pairs(self):
        """测试连续括号对"""
        solution = Solution()
        s = "()()"
        expected = 4
        self.assertEqual(solution.longestValidParentheses(s), expected)

    def test_mixed_nested_and_consecutive(self):
        """测试嵌套和连续的混合"""
        solution = Solution()
        s = "(()())"
        expected = 6
        self.assertEqual(solution.longestValidParentheses(s), expected)

    def test_complex_string(self):
        """测试复杂字符串"""
        solution = Solution()
        s = "())(())"
        expected = 4  # ")(())" 或 "()()"
        self.assertEqual(solution.longestValidParentheses(s), expected)

    def test_all_open_parentheses(self):
        """测试全为左括号"""
        solution = Solution()
        s = "((((("
        expected = 0
        self.assertEqual(solution.longestValidParentheses(s), expected)

    def test_all_close_parentheses(self):
        """测试全为右括号"""
        solution = Solution()
        s = ")))))"
        expected = 0
        self.assertEqual(solution.longestValidParentheses(s), expected)

    def test_long_valid_with_preceding_close(self):
        """测试前面有右括号的合法子串"""
        solution = Solution()
        s = ")()()"
        expected = 4  # "()()"
        self.assertEqual(solution.longestValidParentheses(s), expected)

    def test_long_valid_with_trailing_open(self):
        """测试后面有左括号的合法子串"""
        solution = Solution()
        s = "()((()))"
        expected = 6  # "((()))"
        self.assertEqual(solution.longestValidParentheses(s), expected)

    def test_multiple_valid_segments(self):
        """测试多个合法段"""
        solution = Solution()
        s = "())(())()"
        expected = 4  # "(())" 或 "()()"
        self.assertEqual(solution.longestValidParentheses(s), expected)

    def test_complex_nested_structure(self):
        """测试复杂嵌套结构"""
        solution = Solution()
        s = "((()))"
        expected = 6
        self.assertEqual(solution.longestValidParentheses(s), expected)

    def test_alternating_pattern(self):
        """测试交替模式"""
        solution = Solution()
        s = "()()()()"
        expected = 8
        self.assertEqual(solution.longestValidParentheses(s), expected)

    def test_deep_nesting_with_interruption(self):
        """测试深度嵌套被打断"""
        solution = Solution()
        s = "((()))(()"
        expected = 6  # "((()))"
        self.assertEqual(solution.longestValidParentheses(s), expected)

    def test_unbalanced_with_valid_segments(self):
        """测试不平衡但有合法段的字符串"""
        solution = Solution()
        s = "(()())())(()"
        expected = 6  # "(()())" 或 "()()"
        self.assertEqual(solution.longestValidParentheses(s), expected)

    def test_very_long_string(self):
        """测试超长字符串"""
        solution = Solution()
        # 创建10000个括号的交替模式
        s = "()" * 5000
        expected = 10000
        self.assertEqual(solution.longestValidParentheses(s), expected)

    def test_very_long_nested_string(self):
        """测试超长嵌套字符串"""
        solution = Solution()
        s = "(" * 5000 + ")" * 5000
        expected = 10000
        self.assertEqual(solution.longestValidParentheses(s), expected)

    def test_edge_case_max_length(self):
        """测试最大长度边界"""
        solution = Solution()
        # 30000个括号（约束的最大值）
        s = "()" * 15000
        expected = 30000
        self.assertEqual(solution.longestValidParentheses(s), expected)

    def test_edge_case_with_only_opens_and_closes(self):
        """测试左右括号数量不同的情况"""
        solution = Solution()
        s = "((((()))))((((("
        expected = 10  # "((((()))))"
        self.assertEqual(solution.longestValidParentheses(s), expected)

    def test_edge_case_starting_with_close(self):
        """测试以右括号开头的情况"""
        solution = Solution()
        s = ")))((())"
        expected = 4  # "(())"
        self.assertEqual(solution.longestValidParentheses(s), expected)

    def test_edge_case_ending_with_open(self):
        """测试以左括号结尾的情况"""
        solution = Solution()
        s = "(()))((("
        expected = 4  # "(())"
        self.assertEqual(solution.longestValidParentheses(s), expected)

    def test_zero_length_string(self):
        """测试零长度字符串"""
        solution = Solution()
        s = ""
        expected = 0
        self.assertEqual(solution.longestValidParentheses(s), expected)

    def test_all_pairs_with_extra_close(self):
        """测试所有括号对但多一个右括号"""
        solution = Solution()
        s = "()()()" + ")"
        expected = 6  # "()()()"
        self.assertEqual(solution.longestValidParentheses(s), expected)


if __name__ == "__main__":
    unittest.main()
