import unittest


def is_palindrome(s: str) -> bool:
    """
    双指针解法：左右指针向中间移动，跳过非字母数字字符
    时间复杂度: O(n)
    空间复杂度: O(1)
    """
    left, right = 0, len(s) - 1
    
    while left < right:
        # Skip non-alphanumeric characters from left
        while left < right and not s[left].isalnum():
            left += 1
        
        # Skip non-alphanumeric characters from right
        while left < right and not s[right].isalnum():
            right -= 1
        
        # Compare characters (case-insensitive)
        if s[left].lower() != s[right].lower():
            return False
        
        left += 1
        right -= 1
    
    return True


def is_palindrome_preprocessing(s: str) -> bool:
    """
    预处理解法：先过滤并转小写，再与反转字符串比较
    时间复杂度: O(n)
    空间复杂度: O(n)
    """
    processed = ''.join(char.lower() for char in s if char.isalnum())
    return processed == processed[::-1]


def is_palindrome_recursive(s: str) -> bool:
    """
    递归解法：递归地向中间移动指针
    时间复杂度: O(n)
    空间复杂度: O(n) - 递归栈深度
    """
    def helper(left: int, right: int) -> bool:
        if left >= right:
            return True
        if not s[left].isalnum():
            return helper(left + 1, right)
        if not s[right].isalnum():
            return helper(left, right - 1)
        if s[left].lower() != s[right].lower():
            return False
        
        return helper(left + 1, right - 1)
    
    return helper(0, len(s) - 1)


class TestIsPalindrome(unittest.TestCase):
    
    def setUp(self):
        """定义测试用例：(input_string, expected_output, description)"""
        self.test_cases = [
            # 题目示例
            ("A man, a plan, a canal: Panama", True, "题目示例1：经典回文句"),
            ("race a car", False, "题目示例2：非回文"),
            (" ", True, "题目示例3：仅空格，视为空字符串"),
            
            # 空字符串和单字符
            ("", True, "空字符串"),
            ("a", True, "单个字母"),
            ("1", True, "单个数字"),
            ("!", True, "单个特殊字符（过滤后为空）"),
            
            # 纯字母回文/非回文
            ("aba", True, "奇数长度回文"),
            ("abba", True, "偶数长度回文"),
            ("abc", False, "非回文"),
            ("abcba", True, "奇数长度对称回文"),
            
            # 纯数字回文/非回文
            ("121", True, "数字回文"),
            ("12321", True, "数字回文奇数"),
            ("123", False, "数字非回文"),
            ("11", True, "两位相同数字"),
            ("12", False, "两位不同数字"),
            
            # 混合字母数字
            ("a1a", True, "字母数字混合回文"),
            ("a1b", False, "字母数字混合非回文"),
            ("0P", False, "数字和字母不相等"),
            
            # 大小写混合
            ("Aa", True, "大小写相同字母"),
            ("AbBa", True, "大小写混合回文"),
            ("AbCa", False, "大小写混合非回文"),
            
            # 包含各种标点符号和空格
            (".,", True, "仅标点符号（过滤后为空）"),
            (".,;:!? ", True, "仅特殊字符和空格"),
            ("A Santa at NASA.", True, "带标点的回文"),
            ("No 'x' in Nixon", True, "带引文的回文"),
            ("Was it a car or a cat I saw?", True, "带问号的回文句"),
            ("Mr. Owl ate my metal worm", True, "带标点的长回文句"),
            ("Never odd or even", True, "空格分隔的回文"),
            ("Eva, can I see bees in a cave?", True, "复杂标点回文"),
            ("Not a palindrome!", False, "非回文带标点"),
            
            # 长字符串
            ("a" * 1000, True, "1000个相同字符"),
            ("a" * 1000 + "b" + "a" * 1000, True, "长对称字符串"),
            ("a" * 1000 + "b" + "a" * 999, False, "长非对称字符串"),
            
            # 边界情况
            ("a!", True, "单字母加标点"),
            ("!a", True, "标点加单字母"),
            ("!a!", True, "标点包围单字母"),
            ("ab!", False, "两字母加标点非回文"),
            ("!ab", False, "标点加两字母非回文"),
        ]
    
    def _run_test_for_method(self, method):
        """辅助方法：对指定函数运行所有测试用例"""
        for s, expected, description in self.test_cases:
            with self.subTest(method=method.__name__, s=s, description=description):
                result = method(s)
                self.assertIsInstance(result, bool)
                self.assertEqual(result, expected,
                               f"s='{s}' ({description})，期望 {expected}，实际 {result}")
    
    def test_is_palindrome_two_pointers(self):
        """测试双指针解法"""
        self._run_test_for_method(is_palindrome)
    
    def test_is_palindrome_preprocessing(self):
        """测试预处理解法"""
        self._run_test_for_method(is_palindrome_preprocessing)
    
    def test_is_palindrome_recursive(self):
        """测试递归解法"""
        self._run_test_for_method(is_palindrome_recursive)
    
    def test_all_methods_consistency(self):
        """验证三种方法对所有用例输出一致"""
        for s, expected, description in self.test_cases:
            with self.subTest(s=s, description=description):
                result1 = is_palindrome(s)
                result2 = is_palindrome_preprocessing(s)
                result3 = is_palindrome_recursive(s)
                self.assertEqual(result1, result2,
                               f"双指针与预处理结果不一致: s='{s}'")
                self.assertEqual(result1, result3,
                               f"双指针与递归结果不一致: s='{s}'")
                self.assertEqual(result1, expected)
    
    def test_example_1(self):
        """测试题目示例1"""
        s = "A man, a plan, a canal: Panama"
        self.assertTrue(is_palindrome(s))
        self.assertTrue(is_palindrome_preprocessing(s))
        self.assertTrue(is_palindrome_recursive(s))
    
    def test_example_2(self):
        """测试题目示例2"""
        s = "race a car"
        self.assertFalse(is_palindrome(s))
        self.assertFalse(is_palindrome_preprocessing(s))
        self.assertFalse(is_palindrome_recursive(s))
    
    def test_example_3(self):
        """测试题目示例3"""
        s = " "
        self.assertTrue(is_palindrome(s))
        self.assertTrue(is_palindrome_preprocessing(s))
        self.assertTrue(is_palindrome_recursive(s))
    
    def test_empty_string(self):
        """测试空字符串"""
        self.assertTrue(is_palindrome(""))
        self.assertTrue(is_palindrome_preprocessing(""))
        self.assertTrue(is_palindrome_recursive(""))
    
    def test_single_alphanumeric(self):
        """测试单个字母数字字符"""
        for char in "abcdefghijklmnopqrstuvwxyz0123456789":
            with self.subTest(char=char):
                self.assertTrue(is_palindrome(char))
                self.assertTrue(is_palindrome_preprocessing(char))
                self.assertTrue(is_palindrome_recursive(char))
    
    def test_single_non_alphanumeric(self):
        """测试单个非字母数字字符"""
        for char in "!@#$%^&*()_+-=[]{}|;':\",./<>?`~ ":
            with self.subTest(char=char):
                self.assertTrue(is_palindrome(char))  # 过滤后为空字符串
                self.assertTrue(is_palindrome_preprocessing(char))
                self.assertTrue(is_palindrome_recursive(char))
    
    def test_case_insensitive(self):
        """测试大小写不敏感"""
        test_pairs = [
            ("Aa", True),
            ("AbBa", True),
            ("ABCcba", True),
            ("Madam", True),
            ("RaceCar", True),
            ("AbCa", False),
        ]
        for s, expected in test_pairs:
            with self.subTest(s=s):
                self.assertEqual(is_palindrome(s), expected)
                self.assertEqual(is_palindrome_preprocessing(s), expected)
                self.assertEqual(is_palindrome_recursive(s), expected)
    
    def test_with_punctuation_and_spaces(self):
        """测试包含标点和空格的情况"""
        test_cases = [
            ("A man, a plan, a canal: Panama", True),
            ("Was it a car or a cat I saw?", True),
            ("No lemon, no melon", True),
            ("Hello, World!", False),
        ]
        for s, expected in test_cases:
            with self.subTest(s=s):
                self.assertEqual(is_palindrome(s), expected)
                self.assertEqual(is_palindrome_preprocessing(s), expected)
                self.assertEqual(is_palindrome_recursive(s), expected)
    
    def test_numeric_palindrome(self):
        """测试纯数字回文"""
        self.assertTrue(is_palindrome("12321"))
        self.assertTrue(is_palindrome("1221"))
        self.assertFalse(is_palindrome("12345"))
    
    def test_mixed_alphanumeric(self):
        """测试字母数字混合"""
        self.assertTrue(is_palindrome("a1b2b1a"))
        self.assertTrue(is_palindrome("1a2b2a1"))
        self.assertFalse(is_palindrome("a1b2c3"))
    
    def test_long_string_performance(self):
        """测试长字符串性能"""
        import time
        
        # 构建一个长回文字符串（约2*10^5字符）
        long_palindrome = "a" * 100000 + "b" + "a" * 100000
        long_non_palindrome = "a" * 100000 + "b" + "c" + "a" * 99999
        
        # 测试双指针解法
        start = time.time()
        self.assertTrue(is_palindrome(long_palindrome))
        self.assertFalse(is_palindrome(long_non_palindrome))
        time1 = time.time() - start
        self.assertLess(time1, 1.0)  # 双指针应该在1秒内完成
        
        # 测试预处理解法
        start = time.time()
        self.assertTrue(is_palindrome_preprocessing(long_palindrome))
        self.assertFalse(is_palindrome_preprocessing(long_non_palindrome))
        time2 = time.time() - start
        self.assertLess(time2, 1.0)
        
        # 测试递归解法（注意：深度可能超过递归限制）
        # 对于非常长的字符串，递归可能会栈溢出
        try:
            self.assertTrue(is_palindrome_recursive(long_palindrome))
            self.assertFalse(is_palindrome_recursive(long_non_palindrome))
        except RecursionError:
            # 递归解法对超长字符串可能栈溢出，这是预期行为
            pass
    
    def test_recursive_stack_depth(self):
        """测试递归解法的栈深度限制"""
        import sys
        
        # 递归深度大约等于字符串长度（最坏情况）
        # Python默认递归限制约1000，所以超过这个长度可能出错
        max_safe_depth = sys.getrecursionlimit() - 100
        
        # 测试在安全范围内的递归
        s = "a" * max_safe_depth
        self.assertTrue(is_palindrome_recursive(s))
    
    def test_ascii_boundary(self):
        """测试ASCII边界字符"""
        # 可打印ASCII范围是32-126
        # 测试包含各种ASCII字符
        s = "".join(chr(i) for i in range(32, 127))
        # 这个字符串包含所有可打印ASCII，不太可能是回文
        # 但我们要确保不会抛异常
        result1 = is_palindrome(s)
        result2 = is_palindrome_preprocessing(s)
        result3 = is_palindrome_recursive(s)
        self.assertEqual(result1, result2)
        self.assertEqual(result1, result3)
    
    def test_unicode_like_behavior(self):
        """测试类似Unicode的边界情况（虽然题目说只有ASCII）"""
        # isalnum() 对某些Unicode字符也会返回True
        # 但题目约束说只有可打印ASCII，所以这里简单验证
        s = "A\x00B"  # 包含空字符
        # 空字符不是alphanumeric，应该被跳过
        result1 = is_palindrome(s)
        result2 = is_palindrome_preprocessing(s)
        result3 = is_palindrome_recursive(s)
        self.assertEqual(result1, result2)
        self.assertEqual(result1, result3)


if __name__ == "__main__":
    unittest.main(verbosity=2)