class Solution(object):
    def numDecodings(self, s):

        if not s or s[0] == '0':
            return 0

        if len(s) == 1:
            return 1


        dp = [0] * len(s)

        dp[0] = 1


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



        for index in range(2, len(s)):

            if s[index] != '0':
                dp[index] += dp[index-1]


            val = int(s[index-1:index+1])

            if val >= 10 and val <= 26:
                dp[index] += dp[index-2]


        return dp[len(s)-1]



# ===================================
# 暴力递归验证函数
# 用于随机测试
# ===================================

def brute_force_decode(s):

    def dfs(index):

        if index == len(s):
            return 1


        # 不能以0开头
        if s[index] == '0':
            return 0


        count = dfs(index + 1)


        if index + 1 < len(s):

            num = int(s[index:index+2])

            if 10 <= num <= 26:
                count += dfs(index + 2)


        return count


    return dfs(0)



# ===================================
# 测试代码
# ===================================

def test_num_decodings():

    solution = Solution()


    test_cases = [

        # Example 1
        {
            "input": "12",
            "expected": 2
        },


        # Example 2
        {
            "input": "226",
            "expected": 3
        },


        # Example 3
        {
            "input": "06",
            "expected": 0
        },


        # 单字符
        {
            "input": "8",
            "expected": 1
        },


        # 单个0
        {
            "input": "0",
            "expected": 0
        },


        # 连续数字
        {
            "input": "111",
            "expected": 3
        },


        # 全部可拆分
        {
            "input": "1111",
            "expected": 5
        },


        # 包含0
        {
            "input": "10",
            "expected": 1
        },


        # 20
        {
            "input": "20",
            "expected": 1
        },


        # 非法0
        {
            "input": "30",
            "expected": 0
        },


        # 多个0
        {
            "input": "100",
            "expected": 0
        },


        # 复杂情况
        {
            "input": "12120",
            "expected": 3
        },


        # 最大双位
        {
            "input": "26",
            "expected": 2
        },


        # 超过26
        {
            "input": "27",
            "expected": 1
        },


        # 长字符串
        {
            "input": "111111",
            "expected": 13
        }

    ]



    # 固定测试

    for case in test_cases:

        s = case["input"]
        expected = case["expected"]


        result = solution.numDecodings(s)


        print(
            f"Input: {s}, "
            f"Output: {result}, "
            f"Expected: {expected}"
        )


        assert result == expected, (
            "\nTest failed!\n"
            f"Input: {s}\n"
            f"Expected: {expected}\n"
            f"Got: {result}"
        )


    print("----------------------------")


    # ===================================
    # 随机测试
    # 与暴力递归结果比较
    # ===================================

    import random


    for _ in range(100):

        length = random.randint(1, 8)

        s = ''.join(
            str(random.randint(0, 9))
            for _ in range(length)
        )


        expected = brute_force_decode(s)

        result = solution.numDecodings(s)


        assert result == expected, (
            "\nRandom test failed!\n"
            f"Input: {s}\n"
            f"Expected: {expected}\n"
            f"Got: {result}"
        )


    print("Random tests passed!")

    print("\nAll test cases passed!")



# ===================================
# 运行测试
# ===================================

if __name__ == "__main__":
    test_num_decodings()