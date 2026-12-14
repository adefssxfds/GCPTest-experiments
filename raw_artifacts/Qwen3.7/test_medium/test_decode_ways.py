import unittest


# ==================== 题目解法 ====================
class Solution(object):
    def numDecodings(self, s):
        """
        动态规划解法：计算解码方法的总数。
        时间复杂度: O(n)
        空间复杂度: O(n)
        
        核心思想：
        - dp[i] 表示 s[0:i+1] 的解码方法数
        - 对于每个位置 i，有两种解码方式：
          1. 单独解码 s[i]（如果 s[i] != '0'）
          2. 与前面一位组合解码 s[i-1:i+1]（如果 10 <= val <= 26）
        """
        if not s or s[0] == '0':
            return 0
        if len(s) == 1:
            return 1

        dp = [0] * len(s)
        dp[0] = 1

        # 初始化 dp[1]
        if int(s[:2]) > 26:
            if s[1] != '0':
                dp[1] = 1
            else:
                return 0
        else:
            if s[1] != '0':
                dp[1] = 2
            else:
                dp[1] = 1

        # 状态转移
        for index in range(2, len(s)):
            # 单独解码当前位
            if s[index] != '0':
                dp[index] += dp[index - 1]

            # 与前一位组合解码
            val = int(s[index - 1:index + 1])
            if 10 <= val <= 26:
                dp[index] += dp[index - 2]

        return dp[len(s) - 1]


# ==================== 空间优化版本（可选） ====================
class SolutionOptimized(object):
    def numDecodings(self, s):
        """
        空间优化版本：只使用两个变量代替整个 dp 数组。
        时间复杂度: O(n)
        空间复杂度: O(1)
        """
        if not s or s[0] == '0':
            return 0
        if len(s) == 1:
            return 1

        # prev2 = dp[i-2], prev1 = dp[i-1]
        prev2 = 1  # dp[0]
        
        # 计算 dp[1]
        if s[1] != '0':
            prev1 = 1
        else:
            prev1 = 0
        
        if 10 <= int(s[:2]) <= 26:
            prev1 += prev2

        for i in range(2, len(s)):
            current = 0
            
            # 单独解码
            if s[i] != '0':
                current += prev1
            
            # 组合解码
            val = int(s[i - 1:i + 1])
            if 10 <= val <= 26:
                current += prev2
            
            prev2 = prev1
            prev1 = current
        
        return prev1


# ==================== 测试代码 ====================
class TestNumDecodings(unittest.TestCase):
    """解码方法（Decode Ways）单元测试"""

    def setUp(self):
        self.solution = Solution()
        self.solution_opt = SolutionOptimized()

    def _test_both_solutions(self, s, expected):
        """辅助方法：同时测试两种解法"""
        result1 = self.solution.numDecodings(s)
        result2 = self.solution_opt.numDecodings(s)
        self.assertEqual(result1, expected,
                        f"s='{s}' 时，期望 {expected}，实际 {result1}")
        self.assertEqual(result2, expected,
                        f"s='{s}' 时（优化版），期望 {expected}，实际 {result2}")
        self.assertEqual(result1, result2,
                        f"s='{s}' 时两种解法结果不一致")

    def test_example_1(self):
        """测试题目示例1: s = "12" -> 2"""
        self._test_both_solutions("12", 2)

    def test_example_2(self):
        """测试题目示例2: s = "226" -> 3"""
        self._test_both_solutions("226", 3)

    def test_example_3(self):
        """测试题目示例3: s = "06" -> 0"""
        self._test_both_solutions("06", 0)

    def test_single_digit_valid(self):
        """测试单个有效数字"""
        for digit in "123456789":
            with self.subTest(digit=digit):
                self._test_both_solutions(digit, 1)

    def test_single_digit_zero(self):
        """测试单个0（无效）"""
        self._test_both_solutions("0", 0)

    def test_leading_zero(self):
        """测试前导零的情况"""
        self._test_both_solutions("01", 0)
        self._test_both_solutions("00", 0)
        self._test_both_solutions("012", 0)
        self._test_both_solutions("026", 0)

    def test_zero_in_middle(self):
        """测试中间有0的情况"""
        # "10" 只能解码为 "J"
        self._test_both_solutions("10", 1)
        # "20" 只能解码为 "T"
        self._test_both_solutions("20", 1)
        # "101" -> "JA" (10,1) 或 "J" 后面接 1，但 0 不能单独解码
        # 实际上 "101" -> (10,1) = "JA"，只有1种
        self._test_both_solutions("101", 1)
        # "110" -> (1,10) = "AJ" 或 (11,0) 无效，所以只有1种
        self._test_both_solutions("110", 1)

    def test_zero_cannot_be_decoded(self):
        """测试包含无法解码的0的情况"""
        # "30" 无法解码，因为 30 > 26 且 0 不能单独解码
        self._test_both_solutions("30", 0)
        # "40" 同理
        self._test_both_solutions("40", 0)
        # "50" 同理
        self._test_both_solutions("50", 0)
        # "100" -> 10,0 无效；1,00 无效
        self._test_both_solutions("100", 0)

    def test_two_digits_all_cases(self):
        """测试所有两位数情况"""
        # 11-19 且 21-26：可以拆分为两个单数字或一个双数字
        for i in range(11, 20):
            self._test_both_solutions(str(i), 2)
        for i in range(21, 27):
            self._test_both_solutions(str(i), 2)
        
        # 27-99：只能拆分为两个单数字
        for i in range(27, 100):
            if '0' not in str(i):  # 不含0
                self._test_both_solutions(str(i), 1)

    def test_three_digits(self):
        """测试三位数情况"""
        self._test_both_solutions("111", 3)  # (1,1,1), (11,1), (1,11)
        self._test_both_solutions("123", 3)  # (1,2,3), (12,3), (1,23)
        self._test_both_solutions("226", 3)  # 题目示例
        self._test_both_solutions("120", 1)  # (1,20) only
        self._test_both_solutions("216", 3)  # (2,1,6), (21,6), (2,16)

    def test_long_string_no_zero(self):
        """测试长字符串无0"""
        self._test_both_solutions("1111", 5)  # Fibonacci-like
        self._test_both_solutions("11111", 8)
        self._test_both_solutions("121212", 9)

    def test_long_string_with_zero(self):
        """测试长字符串含0"""
        self._test_both_solutions("11011", 2)  # (1,10,1,1), (11,0,1,1)无效 -> 实际 (1,10,1,1), (11,01,1)无效 -> 等等
        # 重新分析 "11011":
        # 位置: 0 1 2 3 4 -> 1 1 0 1 1
        # 0不能单独解码，必须和前面组合
        # (1,10,1,1) = 有效
        # (11,01,1) = 01无效
        # (1,1,0,1,1) = 0无效
        # (11,0,1,1) = 0无效
        # 所以只有1种？让我重新算
        # 实际上 dp: dp[0]=1, dp[1]=2, dp[2]: s[2]=0, 不能单独; 10在[10,26], dp[2]+=dp[0]=1
        # dp[3]: s[3]=1!=0, dp[3]+=dp[2]=1; 01=1不在[10,26], 所以dp[3]=1
        # dp[4]: s[4]=1!=0, dp[4]+=dp[3]=1; 11在[10,26], dp[4]+=dp[2]=1+1=2
        # 所以结果是2
        self._test_both_solutions("11011", 2)

    def test_all_twos(self):
        """测试全是2的字符串"""
        self._test_both_solutions("2222", 5)  # 类似斐波那契

    def test_alternating_1_and_0(self):
        """测试交替的1和0"""
        self._test_both_solutions("1010", 1)  # (10,10)
        self._test_both_solutions("101010", 1)  # (10,10,10)

    def test_impossible_decoding(self):
        """测试无法解码的情况"""
        self._test_both_solutions("0", 0)
        self._test_both_solutions("00", 0)
        self._test_both_solutions("01", 0)
        self._test_both_solutions("30", 0)
        self._test_both_solutions("40", 0)
        self._test_both_solutions("50", 0)
        self._test_both_solutions("60", 0)
        self._test_both_solutions("70", 0)
        self._test_both_solutions("80", 0)
        self._test_both_solutions("90", 0)
        self._test_both_solutions("100", 0)
        self._test_both_solutions("130", 0)

    def test_boundary_values(self):
        """测试边界值"""
        # 最小长度
        self._test_both_solutions("1", 1)
        self._test_both_solutions("9", 1)
        # 最大长度（100位全1）
        self._test_both_solutions("1" * 100, 573147844013817084101)  # 斐波那契数列第101项
        
    def test_max_value_26(self):
        """测试包含26的情况"""
        self._test_both_solutions("26", 2)  # (2,6) 或 (26)
        self._test_both_solutions("2626", 5)

    def test_min_value_10(self):
        """测试包含10的情况"""
        self._test_both_solutions("10", 1)  # 只能 (10)
        self._test_both_solutions("1010", 1)

    def test_consistency_between_solutions(self):
        """验证两种解法在所有测试用例上结果一致"""
        test_cases = [
            "12", "226", "06", "0", "1", "10", "20", "27",
            "111", "123", "1111", "11011", "101010",
            "30", "40", "100", "2222", "2626"
        ]
        for s in test_cases:
            with self.subTest(s=s):
                result1 = self.solution.numDecodings(s)
                result2 = self.solution_opt.numDecodings(s)
                self.assertEqual(result1, result2)


# ==================== 辅助函数：用于手动验证和演示 ====================
def demo_num_decodings(s):
    """演示解码过程"""
    solution = Solution()
    result = solution.numDecodings(s)
    
    print(f"\n输入: s = '{s}'")
    print("-" * 40)
    print(f"解码方法数: {result}")
    print("-" * 40)


if __name__ == "__main__":
    # 运行单元测试
    unittest.main(verbosity=2)
    
    # 可选：演示解码过程
    # demo_num_decodings("12")
    # demo_num_decodings("226")
    # demo_num_decodings("06")