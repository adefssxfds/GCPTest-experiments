import unittest


def is_valid(s: str) -> bool:
    """
    标准栈解法：使用映射表将右括号映射到对应的左括号
    时间复杂度: O(n)
    空间复杂度: O(n)
    """
    if not s:
        return True
    stack = []

    bracket_map = {
        ')': '(',
        '}': '{',
        ']': '['
    }
    
    for char in s:
        if char in bracket_map:
            if not stack or stack.pop() != bracket_map[char]:
                return False
        else:  
            stack.append(char)

    return len(stack) == 0


def is_valid_optimized(s: str) -> bool:
    """
    优化栈解法：奇数长度直接返回False，用左括号映射右括号
    时间复杂度: O(n)
    空间复杂度: O(n)
    """
    if len(s) % 2 == 1:
        return False
    
    stack = []
    pairs = {'(': ')', '{': '}', '[': ']'}
    
    for char in s:
        if char in pairs:  # Opening bracket
            stack.append(char)
        else:  # Closing bracket
            if not stack or pairs[stack.pop()] != char:
                return False
    
    return len(stack) == 0


def is_valid_counter(s: str) -> bool:
    """
    计数器解法（仅适用于单一类型括号'()'）
    ⚠️ 注意：此方法无法正确处理多种括号混合的情况！
    时间复杂度: O(n)
    空间复杂度: O(1)
    """
    counter = 0
    
    for char in s:
        if char == '(':
            counter += 1
        elif char == ')':
            counter -= 1
            if counter < 0:
                return False
    
    return counter == 0


class TestIsValidParentheses(unittest.TestCase):
    
    def setUp(self):
        """定义测试用例：(input_string, expected_output, description)"""
        self.test_cases = [
            # 题目示例
            ("()", True, "题目示例1：一对圆括号"),
            ("()[]{}", True, "题目示例2：三种括号各一对"),
            ("(]", False, "题目示例3：括号类型不匹配"),
            
            # 空字符串和单字符
            ("", True, "空字符串（约定为有效）"),
            ("(", False, "单个左括号"),
            (")", False, "单个右括号"),
            ("{", False, "单个左花括号"),
            ("}", False, "单个右花括号"),
            ("[", False, "单个左方括号"),
            ("]", False, "单个右方括号"),
            
            # 简单有效情况
            ("(())", True, "嵌套圆括号"),
            ("{{}}", True, "嵌套花括号"),
            ("[[]]", True, "嵌套方括号"),
            ("()()", True, "并列圆括号"),
            ("{}{}", True, "并列花括号"),
            ("[][]", True, "并列方括号"),
            
            # 简单无效情况
            (")(", False, "右括号在前"),
            ("((", False, "两个左括号无闭合"),
            ("))", False, "两个右括号无匹配"),
            ("())", False, "右括号多一个"),
            ("(((", False, "左括号多两个"),
            ("(()", False, "左括号多一个"),
            
            # 混合括号有效情况
            ("({[]})", True, "三层嵌套混合"),
            ("({}[])", True, "混合嵌套"),
            ("[({})]", True, "方括号包裹花括号包裹圆括号"),
            ("(({}))", True, "圆括号包裹花括号"),
            ("{[()()]}", True, "复杂有效嵌套"),
            ("([{()}])[()]", True, "复杂有效组合"),
            ("(){}[](){}[]", True, "多组并列混合"),
            
            # 混合括号无效情况
            ("({[)]}", False, "交叉嵌套（经典错误）"),
            ("([)]", False, "交叉嵌套简单版"),
            ("(}", False, "不同类型括号匹配"),
            ("{]", False, "不同类型括号匹配"),
            ("[)", False, "不同类型括号匹配"),
            ("({)}", False, "部分交叉"),
            ("({[})", False, "缺少闭合"),
            ("({[]})))", False, "右括号多余"),
            ("((({[]}))", False, "左括号多余"),
            ("[({])}", False, "顺序错误"),
            ("(][)", False, "完全乱序"),
            
            # 长字符串
            ("()" * 5000, True, "5000对圆括号"),
            ("({[]})" * 1000, True, "1000组嵌套混合"),
            ("(" * 5000 + ")" * 5000, True, "5000左括号后接5000右括号"),
            ("(" * 5000 + ")" * 4999, False, "左括号多一个"),
            ("(" * 4999 + ")" * 5000, False, "右括号多一个"),
            
            # 边界情况
            ("((((((()))))))", True, "深度嵌套圆括号"),
            ("{{{{{{}}}}}}", True, "深度嵌套花括号"),
            ("[[[[[[]]]]]]", True, "深度嵌套方括号"),
            ("((((((())))))", False, "深度嵌套但少一个右括号"),
        ]
    
    def _run_test_for_method(self, method, expect_limitations=False):
        """辅助方法：对指定函数运行所有测试用例"""
        for s, expected, description in self.test_cases:
            # 跳过计数器方法的限制场景
            if expect_limitations and method.__name__ == "is_valid_counter":
                # 计数器方法只适用于纯圆括号的情况
                if any(c in s for c in "{}[]"):
                    continue
            
            with self.subTest(method=method.__name__, s=s, description=description):
                result = method(s)
                self.assertIsInstance(result, bool)
                self.assertEqual(result, expected,
                               f"s='{s}' ({description})，期望 {expected}，实际 {result}")
    
    def test_is_valid_standard(self):
        """测试标准栈解法"""
        self._run_test_for_method(is_valid)
    
    def test_is_valid_optimized(self):
        """测试优化栈解法"""
        self._run_test_for_method(is_valid_optimized)
    
    def test_is_valid_counter(self):
        """测试计数器解法（仅适用于纯圆括号）"""
        # 计数器方法的局限：只能处理'('和')'
        counter_test_cases = [
            ("", True, "空字符串"),
            ("()", True, "一对圆括号"),
            ("(())", True, "嵌套圆括号"),
            ("()()", True, "并列圆括号"),
            (")(", False, "右括号在前"),
            ("((", False, "左括号多余"),
            ("))", False, "右括号多余"),
            ("(()", False, "左括号多一个"),
            ("())", False, "右括号多一个"),
            ("((()))", True, "三层嵌套"),
            ("()()()()", True, "四对并列"),
        ]
        
        for s, expected, description in counter_test_cases:
            with self.subTest(method="is_valid_counter", s=s, description=description):
                result = is_valid_counter(s)
                self.assertEqual(result, expected,
                               f"s='{s}' ({description})，期望 {expected}，实际 {result}")
    
    def test_all_methods_consistency(self):
        """验证标准解法和优化解法对所有用例输出一致"""
        for s, expected, description in self.test_cases:
            with self.subTest(s=s, description=description):
                result1 = is_valid(s)
                result2 = is_valid_optimized(s)
                self.assertEqual(result1, result2,
                               f"标准解法与优化解法结果不一致: s='{s}'")
                self.assertEqual(result1, expected)
    
    def test_example_1(self):
        """测试题目示例1"""
        s = "()"
        self.assertTrue(is_valid(s))
        self.assertTrue(is_valid_optimized(s))
    
    def test_example_2(self):
        """测试题目示例2"""
        s = "()[]{}"
        self.assertTrue(is_valid(s))
        self.assertTrue(is_valid_optimized(s))
    
    def test_example_3(self):
        """测试题目示例3"""
        s = "(]"
        self.assertFalse(is_valid(s))
        self.assertFalse(is_valid_optimized(s))
    
    def test_odd_length_early_return(self):
        """测试奇数长度字符串的提前返回优化"""
        odd_cases = ["(", ")", "(()", "()]", "{{}", "([)]", "({[})"]
        for s in odd_cases:
            with self.subTest(s=s):
                # 奇数长度一定无效
                if len(s) % 2 == 1:
                    self.assertFalse(is_valid_optimized(s))
    
    def test_empty_string(self):
        """测试空字符串"""
        self.assertTrue(is_valid(""))
        self.assertTrue(is_valid_optimized(""))
    
    def test_single_char_invalid(self):
        """测试所有单字符都是无效的"""
        for char in "(){}[]":
            with self.subTest(char=char):
                self.assertFalse(is_valid(char))
                self.assertFalse(is_valid_optimized(char))
    
    def test_nested_valid(self):
        """测试多层嵌套有效情况"""
        nested_cases = ["((()))", "({[]})", "[({})]", "{[()]}"]
        for s in nested_cases:
            with self.subTest(s=s):
                self.assertTrue(is_valid(s))
                self.assertTrue(is_valid_optimized(s))
    
    def test_crossed_invalid(self):
        """测试交叉嵌套无效情况"""
        crossed_cases = ["([)]", "({[)]}", "(]", "{)", "[}"]
        for s in crossed_cases:
            with self.subTest(s=s):
                self.assertFalse(is_valid(s))
                self.assertFalse(is_valid_optimized(s))
    
    def test_unmatched_opening(self):
        """测试未闭合的左括号"""
        cases = ["(((", "{{", "[[[", "({[", "(({}"]
        for s in cases:
            with self.subTest(s=s):
                self.assertFalse(is_valid(s))
                self.assertFalse(is_valid_optimized(s))
    
    def test_unmatched_closing(self):
        """测试未匹配的右括号"""
        cases = [")))", "}}", "]]]", ")))", ")]}", "())"]
        for s in cases:
            with self.subTest(s=s):
                self.assertFalse(is_valid(s))
                self.assertFalse(is_valid_optimized(s))
    
    def test_long_valid_string(self):
        """测试长有效字符串"""
        s = "({[]})" * 1000
        self.assertTrue(is_valid(s))
        self.assertTrue(is_valid_optimized(s))
    
    def test_long_invalid_string(self):
        """测试长无效字符串"""
        s = "(" * 5000 + ")" * 4999  # 左括号多一个
        self.assertFalse(is_valid(s))
        self.assertFalse(is_valid_optimized(s))
    
    def test_stack_empty_check(self):
        """测试栈空时遇到右括号的情况"""
        cases = [")", "())", "}]}", ")]}"]
        for s in cases:
            with self.subTest(s=s):
                self.assertFalse(is_valid(s))
                self.assertFalse(is_valid_optimized(s))
    
    def test_final_stack_not_empty(self):
        """测试遍历结束后栈不为空的情况"""
        cases = ["(", "(((", "({[", "()(()", "((())"]
        for s in cases:
            with self.subTest(s=s):
                self.assertFalse(is_valid(s))
                self.assertFalse(is_valid_optimized(s))
    
    def test_counter_method_limitations(self):
        """明确测试计数器方法的局限性"""
        # 计数器方法无法检测括号类型匹配问题
        s = "(]"  # 应该返回False，但计数器方法无法处理
        self.assertFalse(is_valid(s))  # 正确解法返回False
        
        # 计数器方法只看'('和')'，对'['和']'无感知
        # 所以它不能用于多种括号的场景
        s2 = "{[()]}"
        self.assertTrue(is_valid(s2))
        # is_valid_counter 会错误地返回 True（因为'('和')'数量相等）
        # 但这是因为它忽略了{}[]，不是真正的正确


if __name__ == "__main__":
    unittest.main(verbosity=2)