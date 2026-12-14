import unittest
from typing import Dict
import random


# 这里复制您提供的三种实现
def is_valid(s: str) -> bool:
    if not s:
        return True
    stack = []

    bracket_map: Dict[str, str] = {")": "(", "}": "{", "]": "["}

    for char in s:
        if char in bracket_map:
            if not stack or stack.pop() != bracket_map[char]:
                return False
        else:
            stack.append(char)

    return len(stack) == 0


def is_valid_optimized(s: str) -> bool:
    if len(s) % 2 == 1:
        return False

    stack = []
    pairs = {"(": ")", "{": "}", "[": "]"}

    for char in s:
        if char in pairs:  # Opening bracket
            stack.append(char)
        else:  # Closing bracket
            if not stack or pairs[stack.pop()] != char:
                return False

    return len(stack) == 0


def is_valid_counter(s: str) -> bool:
    counter = 0

    for char in s:
        if char == "(":
            counter += 1
        elif char == ")":
            counter -= 1
            if counter < 0:
                return False

    return counter == 0


class TestValidParentheses(unittest.TestCase):
    """测试验证括号字符串是否有效"""

    def test_example_1(self):
        """测试示例1: s = "()" -> True"""
        s = "()"

        self.assertTrue(is_valid(s))
        self.assertTrue(is_valid_optimized(s))
        # 计数器方法只能处理圆括号
        self.assertTrue(is_valid_counter(s))

    def test_example_2(self):
        """测试示例2: s = "()[]{}" -> True"""
        s = "()[]{}"

        self.assertTrue(is_valid(s))
        self.assertTrue(is_valid_optimized(s))
        # 计数器方法不能处理方括号和花括号
        # 跳过 is_valid_counter 测试

    def test_example_3(self):
        """测试示例3: s = "(]" -> False"""
        s = "(]"

        self.assertFalse(is_valid(s))
        self.assertFalse(is_valid_optimized(s))
        # 计数器方法会错误地返回 True，因为它只检查圆括号
        # 所以跳过

    def test_empty_string(self):
        """测试空字符串 -> True"""
        s = ""

        self.assertTrue(is_valid(s))
        self.assertTrue(is_valid_optimized(s))
        self.assertTrue(is_valid_counter(s))

    def test_single_opening_bracket(self):
        """测试单个左括号 -> False"""
        test_cases = ["(", "{", "["]

        for s in test_cases:
            with self.subTest(s=s):
                self.assertFalse(is_valid(s))
                self.assertFalse(is_valid_optimized(s))
                # 计数器方法对单个 '(' 返回 False
                if s == "(":
                    self.assertFalse(is_valid_counter(s))

    def test_single_closing_bracket(self):
        """测试单个右括号 -> False"""
        test_cases = [")", "}", "]"]

        for s in test_cases:
            with self.subTest(s=s):
                self.assertFalse(is_valid(s))
                self.assertFalse(is_valid_optimized(s))
                if s == ")":
                    self.assertFalse(is_valid_counter(s))

    def test_simple_valid(self):
        """测试简单的有效括号"""
        test_cases = [
            "()",
            "[]",
            "{}",
            "()[]",
            "[]()",
            "{}()",
            "(){}[]",
            "([])",
            "{[]}",
            "([{}])",
        ]

        for s in test_cases:
            with self.subTest(s=s):
                self.assertTrue(is_valid(s))
                self.assertTrue(is_valid_optimized(s))

    def test_simple_invalid(self):
        """测试简单的无效括号"""
        test_cases = [
            "((",
            "))",
            "([)]",
            "(((",
            ")))",
            "({)}",
            "[(])",
            "({[}])",
            "())(",
            ")(()",
        ]

        for s in test_cases:
            with self.subTest(s=s):
                self.assertFalse(is_valid(s))
                self.assertFalse(is_valid_optimized(s))

    def test_nested_valid(self):
        """测试嵌套的有效括号"""
        test_cases = [
            "()()",
            "(())",
            "(()())",
            "((()))",
            "()()()",
            "(()(()))",
            "((()()))",
            "((()()))()",
            "(([]))",
            "([{}])",
            "({[]})",
            "(({[]}))",
            "(({[]})[])",
        ]

        for s in test_cases:
            with self.subTest(s=s):
                self.assertTrue(is_valid(s))
                self.assertTrue(is_valid_optimized(s))

    def test_nested_invalid(self):
        """测试嵌套的无效括号"""
        test_cases = [
            "((())",
            "(()))",
            "(()()))",
            "((()))(",
            ")(()())",
            "(()()",
            "((()))]",
            "[((()))",
            "(([))]",
            "(([)]",
        ]

        for s in test_cases:
            with self.subTest(s=s):
                self.assertFalse(is_valid(s))
                self.assertFalse(is_valid_optimized(s))

    def test_mixed_valid(self):
        """测试混合的有效括号"""
        test_cases = [
            "(){}[]",
            "({[]})",
            "([]){}",
            "({})[]",
            "({[]})()",
            "()({[]})",
            "([]){()}",
            "{()}[]{}",
            "[{()}]",
            "({})[{}]",
        ]

        for s in test_cases:
            with self.subTest(s=s):
                self.assertTrue(is_valid(s))
                self.assertTrue(is_valid_optimized(s))

    def test_mixed_invalid(self):
        """测试混合的无效括号"""
        test_cases = [
            "(}{)",
            "({)}",
            "([)]",
            "{(})",
            "[(])",
            "({[}])",
            "([)]{}",
            "({)}[]",
            "({[}])()",
            "()({[}])",
        ]

        for s in test_cases:
            with self.subTest(s=s):
                self.assertFalse(is_valid(s))
                self.assertFalse(is_valid_optimized(s))

    def test_long_valid(self):
        """测试长的有效字符串（最大长度 10^4）"""
        # 创建长度为 10000 的有效字符串
        base = "(){}[]" * 1666 + "()"  # 10000 个字符
        self.assertEqual(len(base), 10000)

        self.assertTrue(is_valid(base))
        self.assertTrue(is_valid_optimized(base))

    def test_long_invalid(self):
        """测试长的无效字符串"""
        # 创建长度为 10000 的无效字符串（最后一个不匹配）
        base = "(){}[]" * 1666 + "("
        self.assertEqual(len(base), 9997)  # 为了保持长度，使用接近的

        # 创建恰好 10000 的无效字符串
        invalid = "(){}[]" * 1666 + "(("
        self.assertEqual(len(invalid), 10000)

        self.assertFalse(is_valid(invalid))
        self.assertFalse(is_valid_optimized(invalid))

    def test_odd_length(self):
        """测试奇数长度的字符串"""
        test_cases = [
            "(",
            "()(",
            "()[](",
            "(){}[",
            "((()))(",
        ]

        for s in test_cases:
            with self.subTest(s=s):
                self.assertFalse(is_valid(s))
                self.assertFalse(is_valid_optimized(s))  # 优化版本会提前返回 False

    def test_all_implementations_consistency_for_round_brackets(self):
        """测试三种实现在圆括号上的一致性"""
        import random

        for _ in range(30):
            # 生成只包含圆括号的随机字符串
            length = random.randint(0, 20)
            s = "".join(random.choice("()") for _ in range(length))

            result1 = is_valid(s)
            result2 = is_valid_optimized(s)
            result3 = is_valid_counter(s)

            # 对于只包含圆括号的字符串，三种实现应该一致
            self.assertEqual(result1, result2)
            self.assertEqual(result1, result3)

    def test_all_implementations_consistency_for_mixed_brackets(self):
        """测试三种实现在混合括号上的一致性"""
        import random

        # 计数器方法不能处理混合括号，所以只测试前两种实现
        for _ in range(30):
            # 生成包含各种括号的随机字符串
            length = random.randint(0, 20)
            s = "".join(random.choice("(){}[]") for _ in range(length))

            result1 = is_valid(s)
            result2 = is_valid_optimized(s)

            self.assertEqual(result1, result2)

    def test_counter_method_only_round_brackets(self):
        """测试计数器方法只适用于圆括号"""
        # 计数器方法应该正确处理圆括号
        self.assertTrue(is_valid_counter("()"))
        self.assertTrue(is_valid_counter("(())"))
        self.assertTrue(is_valid_counter("()()"))
        self.assertTrue(is_valid_counter("((()))"))

        # 计数器方法对于非圆括号会给出错误结果
        # 但它仍然会执行，只是逻辑上不正确
        # 这里不测试这些情况，因为计数器方法只设计用于圆括号

    def test_optimized_early_return(self):
        """测试优化版本的提前返回"""
        # 奇数长度应该立即返回 False
        self.assertFalse(is_valid_optimized("("))
        self.assertFalse(is_valid_optimized("()("))
        self.assertFalse(is_valid_optimized("((()))("))

        # 偶数长度但无效的也应该返回 False
        self.assertFalse(is_valid_optimized("([)]"))
        self.assertFalse(is_valid_optimized("({)}"))


class TestValidParenthesesEdgeCases(unittest.TestCase):
    """测试边界情况和异常处理"""

    def test_max_length(self):
        """测试最大长度（10^4）"""
        # 创建长度为 10000 的有效字符串
        s = "()" * 5000
        self.assertEqual(len(s), 10000)

        self.assertTrue(is_valid(s))
        self.assertTrue(is_valid_optimized(s))

    def test_min_length(self):
        """测试最小长度（1）"""
        test_cases = ["(", ")", "{", "}", "[", "]"]

        for s in test_cases:
            with self.subTest(s=s):
                self.assertFalse(is_valid(s))
                self.assertFalse(is_valid_optimized(s))
                if s == "(" or s == ")":
                    self.assertFalse(is_valid_counter(s))

    def test_only_opening(self):
        """测试只有左括号"""
        test_cases = [
            "(((((",
            "{{{{{",
            "[[[[[",
            "({[({[",
        ]

        for s in test_cases:
            with self.subTest(s=s):
                self.assertFalse(is_valid(s))
                self.assertFalse(is_valid_optimized(s))

    def test_only_closing(self):
        """测试只有右括号"""
        test_cases = [
            ")))))",
            "}}}}}",
            "]]]]]",
            ")}])}])",
        ]

        for s in test_cases:
            with self.subTest(s=s):
                self.assertFalse(is_valid(s))
                self.assertFalse(is_valid_optimized(s))

    def test_wrong_order(self):
        """测试错误的顺序"""
        test_cases = [
            ")(",
            "}{",
            "][",
            "())(",
            ")(()",
            "())(()",
            "((()) )",  # 注意空格，但这里不包含空格
        ]

        for s in test_cases:
            with self.subTest(s=s):
                self.assertFalse(is_valid(s))
                self.assertFalse(is_valid_optimized(s))

    def test_unmatched_closing(self):
        """测试未匹配的右括号"""
        test_cases = [
            "())",
            "(()",
            "())()",
            "(()))",
            "((())))(()",
        ]

        for s in test_cases:
            with self.subTest(s=s):
                self.assertFalse(is_valid(s))
                self.assertFalse(is_valid_optimized(s))

    def test_empty_stack_at_end(self):
        """测试栈是否为空"""
        # 这些字符串应该使栈为空
        valid_strings = ["()", "()()", "(())", "(()())"]
        for s in valid_strings:
            # 内部验证栈是否为空
            stack = []
            for char in s:
                if char in "({[":
                    stack.append(char)
                else:
                    if stack:
                        stack.pop()
            self.assertEqual(len(stack), 0)

    def test_balanced_but_wrong_type(self):
        """测试平衡但类型不匹配"""
        test_cases = [
            "(}",
            "[)",
            "{]",
            "({)}",
            "([)]",
            "{(})",
        ]

        for s in test_cases:
            with self.subTest(s=s):
                self.assertFalse(is_valid(s))
                self.assertFalse(is_valid_optimized(s))

    def test_very_deep_nesting(self):
        """测试深度嵌套"""
        # 创建深度嵌套的括号（5000层）
        s = "(" * 5000 + ")" * 5000
        self.assertEqual(len(s), 10000)

        self.assertTrue(is_valid(s))
        self.assertTrue(is_valid_optimized(s))

        # 创建深度嵌套但错误
        s = "(" * 5000 + ")" * 4999 + "("
        self.assertFalse(is_valid(s))
        self.assertFalse(is_valid_optimized(s))

    def test_mixed_deep_nesting(self):
        """测试混合深度嵌套"""
        s = "(" * 1000 + "[" * 1000 + "{" * 1000 + "}" * 1000 + "]" * 1000 + ")" * 1000
        self.assertEqual(len(s), 6000)

        self.assertTrue(is_valid(s))
        self.assertTrue(is_valid_optimized(s))

        # 嵌套顺序错误
        s = (
            "(" * 1000
            + "[" * 1000
            + "{" * 1000
            + "}" * 1000
            + "]" * 999
            + ")" * 1000
            + "]"
        )
        self.assertFalse(is_valid(s))
        self.assertFalse(is_valid_optimized(s))

    def test_input_type(self):
        """测试输入类型"""
        test_cases = ["()", "[]", "{}", "()[]{}"]

        for s in test_cases:
            self.assertIsInstance(is_valid(s), bool)
            self.assertIsInstance(is_valid_optimized(s), bool)
            self.assertIsInstance(is_valid_counter(s), bool)


class TestValidParenthesesPerformance(unittest.TestCase):
    """性能测试"""

    def test_stack_method_performance(self):
        """测试栈方法的性能"""
        import time

        # 创建长字符串
        s = "()" * 5000  # 10000 个字符

        start = time.time()
        result = is_valid(s)
        elapsed = time.time() - start

        self.assertTrue(result)
        self.assertLess(elapsed, 0.01)

    def test_optimized_method_performance(self):
        """测试优化方法的性能"""
        import time

        s = "()" * 5000

        start = time.time()
        result = is_valid_optimized(s)
        elapsed = time.time() - start

        self.assertTrue(result)
        self.assertLess(elapsed, 0.01)

    def test_counter_method_performance(self):
        """测试计数器方法的性能"""
        import time

        s = "()" * 5000

        start = time.time()
        result = is_valid_counter(s)
        elapsed = time.time() - start

        self.assertTrue(result)
        self.assertLess(elapsed, 0.01)

    def test_performance_comparison(self):
        """比较三种方法的性能"""
        import time

        s = "()" * 5000

        # 测试栈方法
        start = time.time()
        is_valid(s)
        stack_time = time.time() - start

        # 测试优化方法
        start = time.time()
        is_valid_optimized(s)
        optimized_time = time.time() - start

        # 测试计数器方法
        start = time.time()
        is_valid_counter(s)
        counter_time = time.time() - start

        # 打印性能结果
        print(f"Stack method time: {stack_time:.6f}s")
        print(f"Optimized method time: {optimized_time:.6f}s")
        print(f"Counter method time: {counter_time:.6f}s")

        # 所有方法都应该很快
        self.assertLess(stack_time, 0.01)
        self.assertLess(optimized_time, 0.01)
        self.assertLess(counter_time, 0.01)

    def test_worst_case_performance(self):
        """测试最坏情况下的性能"""
        import time

        # 最坏情况：大量左括号后跟右括号
        s = "(" * 5000 + ")" * 5000

        start = time.time()
        result = is_valid(s)
        elapsed = time.time() - start

        self.assertTrue(result)
        self.assertLess(elapsed, 0.01)

        # 最坏情况的无效字符串
        s = "(" * 5000 + ")" * 4999 + "("

        start = time.time()
        result = is_valid(s)
        elapsed = time.time() - start

        self.assertFalse(result)
        self.assertLess(elapsed, 0.01)


class TestValidParenthesesComprehensive(unittest.TestCase):
    """综合测试"""

    def test_all_valid_combinations_length_4(self):
        """测试长度为4的所有有效组合"""
        import itertools

        brackets = "(){}[]"
        valid_results = set()

        for combo in itertools.product(brackets, repeat=4):
            s = "".join(combo)
            if is_valid(s):
                valid_results.add(s)

        # 验证一些已知的有效组合
        self.assertIn("()()", valid_results)
        self.assertIn("(())", valid_results)
        self.assertIn("()[]", valid_results)
        self.assertIn("[]()", valid_results)
        self.assertIn("{}()", valid_results)
        self.assertIn("(){}", valid_results)

    def test_random_generation(self):
        """测试随机生成的字符串"""
        import random

        for _ in range(50):
            # 生成包含括号的随机字符串
            length = random.randint(1, 20)
            s = "".join(random.choice("(){}[]") for _ in range(length))

            result1 = is_valid(s)
            result2 = is_valid_optimized(s)

            # 两种栈方法应该一致
            self.assertEqual(result1, result2)

            # 对于只包含圆括号的字符串，计数器方法也应该一致
            if all(c in "()" for c in s):
                result3 = is_valid_counter(s)
                self.assertEqual(result1, result3)

    def test_bracket_properties(self):
        """测试括号的性质"""
        # 每个左括号必须有对应的右括号
        # 每个右括号必须有对应的左括号
        # 括号必须正确嵌套

        # 测试对称性
        symmetric_cases = [
            ("()", True),
            ("[]", True),
            ("{}", True),
            ("()[]{}", True),
            ("({[]})", True),
        ]

        for s, expected in symmetric_cases:
            with self.subTest(s=s):
                self.assertEqual(is_valid(s), expected)
                self.assertEqual(is_valid_optimized(s), expected)

        # 测试不对称性
        asymmetric_cases = [
            ("(}", False),
            ("[)", False),
            ("{]", False),
            ("({)}", False),
            ("([)]", False),
            ("{(})", False),
        ]

        for s, expected in asymmetric_cases:
            with self.subTest(s=s):
                self.assertEqual(is_valid(s), expected)
                self.assertEqual(is_valid_optimized(s), expected)

    def test_stress_test(self):
        """压力测试"""
        import random

        # 执行大量随机测试
        for _ in range(100):
            # 生成随机字符串
            length = random.randint(0, 100)
            s = "".join(random.choice("(){}[]") for _ in range(length))

            # 两种栈方法应该一致
            result1 = is_valid(s)
            result2 = is_valid_optimized(s)
            self.assertEqual(result1, result2)

            # 对于只包含圆括号的字符串，测试计数器方法
            if all(c in "()" for c in s):
                result3 = is_valid_counter(s)
                self.assertEqual(result1, result3)


if __name__ == "__main__":
    # 运行所有测试
    unittest.main(verbosity=2)
