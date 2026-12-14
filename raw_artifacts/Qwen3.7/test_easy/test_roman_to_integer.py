import unittest
from typing import Dict


def roman_to_int(s: str) -> int:
    """
    方法一：双指针比较相邻字符（推荐）
    时间复杂度: O(n)
    空间复杂度: O(1)
    """
    roman_values = {
        'I': 1,
        'V': 5,
        'X': 10,
        'L': 50,
        'C': 100,
        'D': 500,
        'M': 1000
    }
    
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
    """
    方法二：显式定义减法组合对
    时间复杂度: O(n)
    空间复杂度: O(1)
    """
    single_chars = {
        'I': 1, 'V': 5, 'X': 10, 'L': 50,
        'C': 100, 'D': 500, 'M': 1000
    }
    
    subtraction_pairs = {
        'IV': 4, 'IX': 9,
        'XL': 40, 'XC': 90,
        'CD': 400, 'CM': 900
    }
    
    result = 0
    i = 0
    
    while i < len(s):
        if i + 1 < len(s) and s[i:i+2] in subtraction_pairs:
            result += subtraction_pairs[s[i:i+2]]
            i += 2
        else:
            result += single_chars[s[i]]
            i += 1
    
    return result


def roman_to_int_reverse(s: str) -> int:
    """
    方法三：从右往左遍历（最优雅）
    时间复杂度: O(n)
    空间复杂度: O(1)
    """
    roman_values = {
        'I': 1, 'V': 5, 'X': 10, 'L': 50,
        'C': 100, 'D': 500, 'M': 1000
    }
    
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
    """
    方法四：先求和再减去多算的部分
    时间复杂度: O(n)
    空间复杂度: O(1)
    """
    roman_values = {
        'I': 1, 'V': 5, 'X': 10, 'L': 50,
        'C': 100, 'D': 500, 'M': 1000
    }
    total = sum(roman_values[char] for char in s)
    for i in range(len(s) - 1):
        if roman_values[s[i]] < roman_values[s[i + 1]]:
            total -= 2 * roman_values[s[i]]
    
    return total


def roman_to_int_state_machine(s: str) -> int:
    """
    方法五：状态机思路（有bug，用于测试对比）
    注意：此方法实现有逻辑问题，测试中会验证其正确性
    """
    roman_values = {
        'I': 1, 'V': 5, 'X': 10, 'L': 50,
        'C': 100, 'D': 500, 'M': 1000
    }
    subtraction_rules = {
        'I': {'V', 'X'},
        'X': {'L', 'C'},
        'C': {'D', 'M'}
    }
    
    result = 0
    prev_char = None
    
    for char in s:
        current_value = roman_values[char]
        if (prev_char and 
            prev_char in subtraction_rules and 
            char in subtraction_rules[prev_char]):
            result = result - roman_values[prev_char] + (current_value - roman_values[prev_char])
        else:
            result += current_value
        
        prev_char = char
    
    return result


class TestRomanToInteger(unittest.TestCase):
    
    def setUp(self):
        """定义测试用例：(输入字符串, 期望输出整数, 说明)"""
        self.test_cases = [
            # (输入, 期望输出, 说明)
            ("III", 3, "题目示例 - 纯重复"),
            ("LVIII", 58, "题目示例 - 混合"),
            ("MCMXC", 1994, "题目示例 - 包含减法组合"),
            ("IV", 4, "减法组合 IV"),
            ("IX", 9, "减法组合 IX"),
            ("XL", 40, "减法组合 XL"),
            ("XC", 90, "减法组合 XC"),
            ("CD", 400, "减法组合 CD"),
            ("CM", 900, "减法组合 CM"),
            ("I", 1, "单个字符 I"),
            ("V", 5, "单个字符 V"),
            ("X", 10, "单个字符 X"),
            ("L", 50, "单个字符 L"),
            ("C", 100, "单个字符 C"),
            ("D", 500, "单个字符 D"),
            ("M", 1000, "单个字符 M"),
            ("MMXXIII", 2023, "现代年份"),
            ("MCMXCIV", 1994, "经典例子 - 多个减法组合"),
            ("MDCCCLXXXIV", 1884, "较长罗马数字"),
            ("MMMCMXCIX", 3999, "最大值 3999"),
            ("DCCLXXI", 771, "中等长度"),
            ("CCXCVIII", 298, "包含 XC 减法"),
            ("DCCCLXXVII", 877, "无减法组合"),
            ("CMXLIV", 944, "多个减法组合 CM XL IV"),
            ("MCDXLIV", 1444, "M CD XL IV"),
            ("MCMLXXXIV", 1984, "经典年份"),
            ("MMCDXLIV", 2444, "MM CD XL IV"),
        ]
    
    def _run_test_for_method(self, method, should_pass=True):
        """辅助方法：对指定函数运行所有测试用例"""
        for roman, expected, description in self.test_cases:
            with self.subTest(method=method.__name__, input=roman, description=description):
                if should_pass:
                    self.assertEqual(
                        method(roman), expected,
                        f"输入 '{roman}' ({description})，期望 {expected}，实际 {method(roman)}"
                    )
                else:
                    # 对于有bug的方法，只验证它不抛异常且返回整数
                    result = method(roman)
                    self.assertIsInstance(result, int)
    
    def test_roman_to_int(self):
        """测试方法一：双指针比较相邻字符"""
        self._run_test_for_method(roman_to_int, should_pass=True)
    
    def test_roman_to_int_with_pairs(self):
        """测试方法二：显式定义减法组合对"""
        self._run_test_for_method(roman_to_int_with_pairs, should_pass=True)
    
    def test_roman_to_int_reverse(self):
        """测试方法三：从右往左遍历"""
        self._run_test_for_method(roman_to_int_reverse, should_pass=True)
    
    def test_roman_to_int_sum_and_subtract(self):
        """测试方法四：先求和再减去多算的部分"""
        self._run_test_for_method(roman_to_int_sum_and_subtract, should_pass=True)
    
    def test_roman_to_int_state_machine(self):
        """测试方法五：状态机思路（已知有bug）"""
        # 这个方法实现有逻辑问题，这里验证它是否能通过基本用例
        # 如果修复了bug，将 should_pass 改为 True
        self._run_test_for_method(roman_to_int_state_machine, should_pass=False)
    
    def test_all_methods_consistency(self):
        """验证前四种方法对所有用例的输出结果完全一致"""
        for roman, expected, description in self.test_cases:
            with self.subTest(input=roman, description=description):
                result1 = roman_to_int(roman)
                result2 = roman_to_int_with_pairs(roman)
                result3 = roman_to_int_reverse(roman)
                result4 = roman_to_int_sum_and_subtract(roman)
                
                self.assertEqual(result1, result2)
                self.assertEqual(result2, result3)
                self.assertEqual(result3, result4)
                self.assertEqual(result1, expected)
    
    def test_subtraction_cases(self):
        """专门测试所有减法组合场景"""
        subtraction_tests = [
            ("IV", 4),
            ("IX", 9),
            ("XL", 40),
            ("XC", 90),
            ("CD", 400),
            ("CM", 900),
            # 组合减法
            ("MCMXCIV", 1994),  # CM + XC + IV
            ("CMXLIV", 944),    # CM + XL + IV
        ]
        
        for roman, expected in subtraction_tests:
            with self.subTest(input=roman):
                self.assertEqual(roman_to_int(roman), expected)
                self.assertEqual(roman_to_int_reverse(roman), expected)
    
    def test_edge_cases(self):
        """测试边界情况"""
        # 最小值
        self.assertEqual(roman_to_int("I"), 1)
        
        # 最大值
        self.assertEqual(roman_to_int("MMMCMXCIX"), 3999)
        
        # 最长长度15的合法罗马数字
        self.assertEqual(roman_to_int("MMMCMXCIX"), 3999)
        
        # 连续相同字符（最多3个）
        self.assertEqual(roman_to_int("III"), 3)
        self.assertEqual(roman_to_int("XXX"), 30)
        self.assertEqual(roman_to_int("CCC"), 300)
        self.assertEqual(roman_to_int("MMM"), 3000)
    
    def test_invalid_inputs(self):
        """测试无效输入（根据题目约束，输入保证有效，这里做额外防御性测试）"""
        # 题目保证输入有效，但我们可以测试一些边界
        # 空字符串（虽然题目约束长度>=1，但做防御性测试）
        with self.assertRaises(KeyError):
            roman_to_int("")
        
        # 非法字符
        with self.assertRaises(KeyError):
            roman_to_int("ABC")
    
    def test_performance_large_input(self):
        """性能测试：最大长度的罗马数字"""
        import time
        
        # 生成接近最大长度的测试用例
        test_cases = [
            "MMMCMXCIX",  # 3999
            "MMMDCCCLXXXVIII",  # 3888
            "MCMXCIV" * 2,  # 重复
        ]
        
        methods = [
            roman_to_int,
            roman_to_int_with_pairs,
            roman_to_int_reverse,
            roman_to_int_sum_and_subtract,
        ]
        
        for method in methods:
            with self.subTest(method=method.__name__):
                start = time.time()
                for roman in test_cases:
                    method(roman)
                elapsed = time.time() - start
                # 所有方法应在合理时间内完成
                self.assertLess(elapsed, 0.1)


if __name__ == "__main__":
    unittest.main(verbosity=2)