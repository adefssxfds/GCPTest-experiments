class Solution(object):

    def isMatch(self, s, p):

        dp = [
            [False for _ in range(len(p) + 1)]
            for _ in range(len(s) + 1)
        ]

        dp[0][0] = True


        # 空字符串匹配 a*b*c*
        for index in range(1, len(dp[0])):

            if p[index - 1] == '*':
                dp[0][index] = dp[0][index - 2]


        for index_i in range(1, len(dp)):

            for index_j in range(1, len(dp[0])):


                if (
                    s[index_i - 1] == p[index_j - 1]
                    or p[index_j - 1] == '.'
                ):

                    dp[index_i][index_j] = (
                        dp[index_i-1][index_j-1]
                    )


                elif p[index_j-1] == '*':


                    # 匹配0次
                    dp[index_i][index_j] = (
                        dp[index_i][index_j-2]
                    )


                    # 匹配多次
                    if (
                        s[index_i-1] == p[index_j-2]
                        or p[index_j-2] == '.'
                    ):

                        dp[index_i][index_j] = (
                            dp[index_i-1][index_j]
                            or dp[index_i][index_j]
                        )


                else:
                    dp[index_i][index_j] = False


        return dp[len(s)][len(p)]



# ==========================
# 测试代码
# ==========================

def test_isMatch():

    solution = Solution()


    test_cases = [

        # LeetCode Example 1
        {
            "s": "aa",
            "p": "a",
            "expected": False
        },


        # LeetCode Example 2
        {
            "s": "aa",
            "p": "a*",
            "expected": True
        },


        # LeetCode Example 3
        {
            "s": "ab",
            "p": ".*",
            "expected": True
        },


        # 空字符串
        {
            "s": "",
            "p": "",
            "expected": True
        },


        # 空字符串匹配 *
        {
            "s": "",
            "p": "a*",
            "expected": True
        },


        # 多个 *
        {
            "s": "",
            "p": "a*b*c*",
            "expected": True
        },


        # 字符不匹配
        {
            "s": "abc",
            "p": "abd",
            "expected": False
        },


        # . 匹配任意字符
        {
            "s": "abc",
            "p": "a.c",
            "expected": True
        },


        # . 匹配失败
        {
            "s": "abc",
            "p": "a.d",
            "expected": False
        },


        # * 匹配多个字符
        {
            "s": "aaa",
            "p": "a*",
            "expected": True
        },


        # * 匹配0次
        {
            "s": "b",
            "p": "ab*",
            "expected": True
        },


        # 复杂情况
        {
            "s": "aab",
            "p": "c*a*b",
            "expected": True
        },


        # 多字符重复
        {
            "s": "mississippi",
            "p": "mis*is*p*.",
            "expected": False
        },


        # 完全匹配
        {
            "s": "hello",
            "p": "hello",
            "expected": True
        },


        # 部分匹配不能通过
        {
            "s": "hello",
            "p": "hell",
            "expected": False
        }

    ]


    for case in test_cases:

        s = case["s"]
        p = case["p"]
        expected = case["expected"]


        result = solution.isMatch(s, p)


        print(
            f"s={s!r}, "
            f"p={p!r}, "
            f"Output={result}, "
            f"Expected={expected}"
        )


        assert result == expected, (
            f"Test failed!\n"
            f"s={s}, p={p}\n"
            f"Expected={expected}, Got={result}"
        )


    print("\nAll test cases passed!")



# ==========================
# 运行测试
# ==========================

if __name__ == "__main__":
    test_isMatch()