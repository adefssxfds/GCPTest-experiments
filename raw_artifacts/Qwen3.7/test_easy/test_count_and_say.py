import unittest


def count_and_say(n: int) -> str:
    if n == 1:
        return "1"
    
    num = "1"
    
    for count_iter in range(1, n):
        index_i, index_j = 0, 0
        count, new_num = 0, ""
        
        while index_j < len(num):
            if num[index_i] != num[index_j]:
                new_num += str(count) + str(num[index_i])
                count = 0
                index_i = index_j
            else:
                count += 1
                index_j += 1
        
        if count > 0:
            new_num += str(count) + str(num[index_i])
        
        num = new_num
    
    return num


def count_and_say_cleaner(n: int) -> str:
    if n == 1:
        return "1"
    
    result = "1"
    
    for _ in range(n - 1):
        new_result = ""
        i = 0
        
        while i < len(result):
            char = result[i]
            count = 1
            
            # Count consecutive identical characters
            while i + count < len(result) and result[i + count] == char:
                count += 1
            
            new_result += str(count) + char
            i += count
        
        result = new_result
    
    return result


class TestCountAndSay(unittest.TestCase):
    """报数序列（Count and Say）单元测试"""
    
    def setUp(self):
        """初始化测试数据"""
        # 前10项的期望结果（用于验证）
        self.expected_sequence = [
            "1",           # n=1
            "11",          # n=2: one 1
            "21",          # n=3: two 1s
            "1211",        # n=4: one 2, one 1
            "111221",      # n=5: one 1, one 2, two 1s
            "312211",      # n=6: three 1s, two 2s, one 1
            "13112221",    # n=7: one 3, one 1, two 2s, two 1s
            "1113213211",  # n=8: one 1, one 3, two 1s, three 2s, one 1
            "31131211131221",  # n=9
            "13211311123113112211",  # n=10
        ]
    
    def _run_test_for_method(self, method):
        """辅助方法：对指定函数运行所有测试用例"""
        for n in range(1, len(self.expected_sequence) + 1):
            expected = self.expected_sequence[n - 1]
            with self.subTest(method=method.__name__, n=n):
                result = method(n)
                self.assertEqual(result, expected, 
                               f"n={n} 时，期望 '{expected}'，实际 '{result}'")
    
    def test_basic_cases_original(self):
        """测试基础用例 - 原始解法"""
        self._run_test_for_method(count_and_say)
    
    def test_basic_cases_cleaner(self):
        """测试基础用例 - 简洁解法"""
        self._run_test_for_method(count_and_say_cleaner)
    
    def test_example_1(self):
        """测试题目示例1: n=4"""
        self.assertEqual(count_and_say(4), "1211")
        self.assertEqual(count_and_say_cleaner(4), "1211")
    
    def test_example_2(self):
        """测试题目示例2: n=1"""
        self.assertEqual(count_and_say(1), "1")
        self.assertEqual(count_and_say_cleaner(1), "1")
    
    def test_n_equals_2(self):
        """测试 n=2"""
        self.assertEqual(count_and_say(2), "11")
        self.assertEqual(count_and_say_cleaner(2), "11")
    
    def test_n_equals_3(self):
        """测试 n=3"""
        self.assertEqual(count_and_say(3), "21")
        self.assertEqual(count_and_say_cleaner(3), "21")
    
    def test_n_equals_5(self):
        """测试 n=5"""
        self.assertEqual(count_and_say(5), "111221")
        self.assertEqual(count_and_say_cleaner(5), "111221")
    
    def test_maximum_n(self):
        """测试最大约束值 n=30"""
        result1 = count_and_say(30)
        result2 = count_and_say_cleaner(30)
        
        # 两种方法结果应一致
        self.assertEqual(result1, result2)
        
        # 结果应只包含数字1、2、3（报数序列的性质）
        self.assertTrue(all(c in "123" for c in result1))
        
        # 结果长度应大于0
        self.assertGreater(len(result1), 0)
    
    def test_both_methods_consistency(self):
        """验证两种方法对所有n(1~30)输出一致"""
        for n in range(1, 31):
            with self.subTest(n=n):
                result1 = count_and_say(n)
                result2 = count_and_say_cleaner(n)
                self.assertEqual(result1, result2,
                               f"n={n} 时两种方法结果不一致")
    
    def test_return_type(self):
        """验证返回值类型为字符串"""
        for n in [1, 5, 10]:
            result = count_and_say(n)
            self.assertIsInstance(result, str)
            
            result = count_and_say_cleaner(n)
            self.assertIsInstance(result, str)
    
    def test_no_empty_string(self):
        """验证不会返回空字符串"""
        for n in range(1, 31):
            self.assertNotEqual(count_and_say(n), "")
            self.assertNotEqual(count_and_say_cleaner(n), "")
    
    def test_only_contains_digits(self):
        """验证结果只包含数字字符"""
        for n in range(1, 31):
            result = count_and_say(n)
            self.assertTrue(result.isdigit(), f"n={n} 结果包含非数字字符")
            
            result = count_and_say_cleaner(n)
            self.assertTrue(result.isdigit(), f"n={n} 结果包含非数字字符")
    
    def test_sequence_growth(self):
        """验证序列长度随n增长而增长（趋势性验证）"""
        prev_len = 0
        for n in range(1, 21):
            result = count_and_say(n)
            curr_len = len(result)
            # 除了n=1到n=2，长度一般是非递减的
            if n > 2:
                self.assertGreaterEqual(curr_len, prev_len,
                                      f"n={n} 时序列长度异常缩短")
            prev_len = curr_len
    
    def test_rle_property(self):
        """验证结果符合RLE编码规则：偶数位是计数，奇数位是数字"""
        for n in range(2, 21):
            result = count_and_say(n)
            # RLE编码结果长度一定是偶数（count+digit成对出现）
            self.assertEqual(len(result) % 2, 0,
                           f"n={n} 结果长度应为偶数，实际为 {len(result)}")
            
            # 验证每对 (count, digit)
            for i in range(0, len(result), 2):
                count_char = result[i]
                digit_char = result[i + 1]
                self.assertIn(count_char, "123456789",
                            f"n={n} 位置{i}的计数应为1-9的数字")
                self.assertIn(digit_char, "123",
                            f"n={n} 位置{i+1}的数字应为1-3")
    
    def test_invalid_input_zero(self):
        """测试无效输入 n=0（虽然约束n>=1，但函数应有一定鲁棒性）"""
        # 根据当前实现，n=0会返回"1"（因为不会进入循环）
        # 这里测试其行为
        result1 = count_and_say(0)
        result2 = count_and_say_cleaner(0)
        self.assertEqual(result1, result2)
    
    def test_invalid_input_negative(self):
        """测试无效输入 n<0"""
        # 当前实现对负数会返回"1"，这里验证两种方法行为一致
        for n in [-1, -5]:
            result1 = count_and_say(n)
            result2 = count_and_say_cleaner(n)
            self.assertEqual(result1, result2)
    
    def test_performance_n30(self):
        """测试n=30的性能（确保不会超时）"""
        import time
        
        start = time.time()
        result1 = count_and_say(30)
        time1 = time.time() - start
        
        start = time.time()
        result2 = count_and_say_cleaner(30)
        time2 = time.time() - start
        
        # 两种方法结果一致
        self.assertEqual(result1, result2)
        
        # 执行时间应小于1秒（宽松限制）
        self.assertLess(time1, 1.0, f"原始方法耗时 {time1:.4f}s 过长")
        self.assertLess(time2, 1.0, f"简洁方法耗时 {time2:.4f}s 过长")


def print_sequence(n: int):
    """辅助函数：打印前n项报数序列（用于手动验证）"""
    print("Count and Say 序列前 {} 项:".format(n))
    print("-" * 50)
    for i in range(1, n + 1):
        print(f"n={i:2d}: {count_and_say(i)}")
    print("-" * 50)


if __name__ == "__main__":
    # 运行单元测试
    unittest.main(verbosity=2)
    
    # 可选：打印序列前几项用于直观验证
    # print_sequence(10)