import unittest


class Solution(object):
    def removeInvalidParentheses(self, s):
        if not s:
            return [""]

        def isValid(s):
            count = 0
            for char in s:
                if char == "(":
                    count += 1
                elif char == ")":
                    count -= 1
                if count < 0:
                    return False
            return count == 0

        queue, result = [s], []
        visited = set()
        visited.add(s)
        level = False

        while queue:
            new_str = queue.pop(0)
            if isValid(new_str):
                result.append(new_str)
                level = True

            if level:
                continue

            for index in range(len(new_str)):
                if not (new_str[index] == "(" or new_str[index] == ")"):
                    continue
                partition_str = new_str[0:index] + new_str[index + 1 :]
                if partition_str not in visited:
                    queue.append(partition_str)
                    visited.add(partition_str)
        return result


class TestRemoveInvalidParentheses(unittest.TestCase):
    def test_example1(self):
        """测试示例1: s = '()())()'"""
        solution = Solution()
        s = "()())()"
        expected = ["(())()", "()()()"]
        result = solution.removeInvalidParentheses(s)
        self.assertEqual(sorted(result), sorted(expected))

    def test_example2(self):
        """测试示例2: s = '(a)())()'"""
        solution = Solution()
        s = "(a)())()"
        expected = ["(a())()", "(a)()()"]
        result = solution.removeInvalidParentheses(s)
        self.assertEqual(sorted(result), sorted(expected))

    def test_example3(self):
        """测试示例3: s = ')('"""
        solution = Solution()
        s = ")("
        expected = [""]
        result = solution.removeInvalidParentheses(s)
        self.assertEqual(result, expected)

    def test_empty_string(self):
        """测试空字符串"""
        solution = Solution()
        s = ""
        expected = [""]
        result = solution.removeInvalidParentheses(s)
        self.assertEqual(result, expected)

    def test_no_parentheses(self):
        """测试没有括号的字符串"""
        solution = Solution()
        s = "abc"
        expected = ["abc"]
        result = solution.removeInvalidParentheses(s)
        self.assertEqual(result, expected)

    def test_already_valid(self):
        """测试已经是有效的字符串"""
        solution = Solution()
        s = "()()"
        expected = ["()()"]
        result = solution.removeInvalidParentheses(s)
        self.assertEqual(result, expected)

    def test_all_open_parentheses(self):
        """测试只有左括号"""
        solution = Solution()
        s = "((("
        expected = [""]
        result = solution.removeInvalidParentheses(s)
        self.assertEqual(result, expected)

    def test_all_close_parentheses(self):
        """测试只有右括号"""
        solution = Solution()
        s = ")))"
        expected = [""]
        result = solution.removeInvalidParentheses(s)
        self.assertEqual(result, expected)

    def test_mixed_letters_and_parentheses(self):
        """测试混合字母和括号"""
        solution = Solution()
        s = "a(b)c(d)"
        expected = ["a(b)c(d)"]
        result = solution.removeInvalidParentheses(s)
        self.assertEqual(result, expected)

    def test_multiple_valid_results(self):
        """测试多个有效结果"""
        solution = Solution()
        s = "()())()"
        expected = ["(())()", "()()()"]
        result = solution.removeInvalidParentheses(s)
        self.assertEqual(sorted(result), sorted(expected))

    def test_complex_mixed(self):
        """测试复杂混合"""
        solution = Solution()
        s = "(a)())()"
        expected = ["(a())()", "(a)()()"]
        result = solution.removeInvalidParentheses(s)
        self.assertEqual(sorted(result), sorted(expected))

    def test_leading_close_parenthesis(self):
        """测试开头是右括号"""
        solution = Solution()
        s = ")()("
        expected = ["()"]
        result = solution.removeInvalidParentheses(s)
        self.assertEqual(result, expected)

    def test_trailing_open_parenthesis(self):
        """测试结尾是左括号"""
        solution = Solution()
        s = "(()"
        expected = ["()"]
        result = solution.removeInvalidParentheses(s)
        self.assertEqual(result, expected)

    def test_multiple_removals(self):
        """测试需要多次移除"""
        solution = Solution()
        s = "())())"
        expected = ["(())", "()()"]
        result = solution.removeInvalidParentheses(s)
        self.assertEqual(sorted(result), sorted(expected))

    def test_only_parentheses_no_letters(self):
        """测试只有括号没有字母的复杂情况"""
        solution = Solution()
        s = "((()))"
        expected = ["((()))"]
        result = solution.removeInvalidParentheses(s)
        self.assertEqual(result, expected)

    def test_unbalanced_with_letters(self):
        """测试带字母的不平衡括号"""
        solution = Solution()
        s = "a(b(c)d"
        expected = ["a(bc)d", "a(bcd)", "abc(d)"]
        # 有多种可能结果，取决于算法实现
        result = solution.removeInvalidParentheses(s)
        # 验证所有结果都是有效的
        for r in result:
            self.assertTrue(self._is_valid(r))
        # 验证所有结果都保持原字母顺序
        for r in result:
            letters = "".join([c for c in r if c.isalpha()])
            self.assertEqual(letters, "abcd")

    def test_duplicate_valid_strings(self):
        """测试重复的有效字符串应该去重"""
        solution = Solution()
        s = "()())()"
        result = solution.removeInvalidParentheses(s)
        # 确保没有重复
        self.assertEqual(len(result), len(set(result)))

    def test_max_removals(self):
        """测试最大移除情况"""
        solution = Solution()
        s = ")))"
        expected = [""]
        result = solution.removeInvalidParentheses(s)
        self.assertEqual(result, expected)

    def test_no_removal_needed(self):
        """测试不需要移除的情况"""
        solution = Solution()
        s = "(a)(b)"
        expected = ["(a)(b)"]
        result = solution.removeInvalidParentheses(s)
        self.assertEqual(result, expected)

    def test_single_open_parenthesis(self):
        """测试单个左括号"""
        solution = Solution()
        s = "("
        expected = [""]
        result = solution.removeInvalidParentheses(s)
        self.assertEqual(result, expected)

    def test_single_close_parenthesis(self):
        """测试单个右括号"""
        solution = Solution()
        s = ")"
        expected = [""]
        result = solution.removeInvalidParentheses(s)
        self.assertEqual(result, expected)

    def test_single_parenthesis_with_letters(self):
        """测试带字母的单个括号"""
        solution = Solution()
        s = "a(b"
        expected = ["ab"]
        result = solution.removeInvalidParentheses(s)
        self.assertEqual(result, expected)

    def test_alternating_parentheses(self):
        """测试交替括号"""
        solution = Solution()
        s = ")(" * 5
        expected = [""]
        result = solution.removeInvalidParentheses(s)
        self.assertEqual(result, expected)

    def test_balanced_with_extra_close(self):
        """测试平衡但有额外右括号"""
        solution = Solution()
        s = "()()())"
        expected = ["()()()"]
        result = solution.removeInvalidParentheses(s)
        self.assertEqual(result, expected)

    def test_balanced_with_extra_open(self):
        """测试平衡但有额外左括号"""
        solution = Solution()
        s = "()()((("
        expected = ["()()"]
        result = solution.removeInvalidParentheses(s)
        self.assertEqual(result, expected)

    def test_multiple_valid_strings_with_letters(self):
        """测试带字母的多个有效字符串"""
        solution = Solution()
        s = "a(b)c)d("
        # 可能的结果
        result = solution.removeInvalidParentheses(s)
        # 验证所有结果都是有效的
        for r in result:
            self.assertTrue(self._is_valid(r))
        # 验证字母顺序保持不变
        for r in result:
            letters = "".join([c for c in r if c.isalpha()])
            self.assertEqual(letters, "abcd")

    def _is_valid(self, s):
        """辅助方法：检查字符串是否有效"""
        count = 0
        for char in s:
            if char == "(":
                count += 1
            elif char == ")":
                count -= 1
            if count < 0:
                return False
        return count == 0

    def test_all_possible_removals(self):
        """测试所有可能的移除"""
        solution = Solution()
        s = "()())()"
        result = solution.removeInvalidParentheses(s)
        # 检查每个结果都是有效的
        for r in result:
            self.assertTrue(self._is_valid(r))
        # 检查移除数量是最小的
        min_removals = len(s) - max([len(r) for r in result])
        for r in result:
            removals = len(s) - len(r)
            self.assertEqual(removals, min_removals)

    def test_large_input_with_many_parentheses(self):
        """测试包含许多括号的大输入"""
        solution = Solution()
        s = "(" * 10 + ")" * 8 + "(" * 5 + ")" * 5
        # 这个测试主要验证性能，不验证具体结果
        result = solution.removeInvalidParentheses(s)
        # 验证所有结果都是有效的
        for r in result:
            self.assertTrue(self._is_valid(r))


if __name__ == "__main__":
    unittest.main()
