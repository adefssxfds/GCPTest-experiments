import unittest


# 将你的源代码类放在这里（或者通过 import 引入）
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
    def setUp(self):
        self.solution = Solution()

    def test_example_1(self):
        """测试示例 1: '()())()'"""
        s = "()())()"
        expected = {"(())()", "()()()"}
        result = self.solution.removeInvalidParentheses(s)
        self.assertEqual(set(result), expected)

    def test_example_2(self):
        """测试示例 2: '(a)())()'"""
        s = "(a)())()"
        expected = {"(a())()", "(a)()()"}
        result = self.solution.removeInvalidParentheses(s)
        self.assertEqual(set(result), expected)

    def test_example_3(self):
        """测试示例 3: ')('"""
        s = ")("
        expected = {""}
        result = self.solution.removeInvalidParentheses(s)
        self.assertEqual(set(result), expected)

    def test_already_valid(self):
        """测试: 字符串本身已经是合法的"""
        s = "()()"
        expected = {"()()"}
        result = self.solution.removeInvalidParentheses(s)
        self.assertEqual(set(result), expected)

    def test_only_letters(self):
        """测试: 只有字母，没有括号"""
        s = "abc"
        expected = {"abc"}
        result = self.solution.removeInvalidParentheses(s)
        self.assertEqual(set(result), expected)

    def test_all_left_parentheses(self):
        """测试: 全是左括号"""
        s = "((("
        expected = {""}
        result = self.solution.removeInvalidParentheses(s)
        self.assertEqual(set(result), expected)

    def test_complex_mixed(self):
        """测试: 复杂的混合情况"""
        s = "())"
        expected = {"()"}
        result = self.solution.removeInvalidParentheses(s)
        self.assertEqual(set(result), expected)

    def test_multiple_valid_results(self):
        """测试: 存在多个合法结果"""
        s = "(()"
        expected = {"()"}
        result = self.solution.removeInvalidParentheses(s)
        self.assertEqual(set(result), expected)


if __name__ == "__main__":
    unittest.main()
