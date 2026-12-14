class Solution(object):

    def numDistinct(self, s, t):

        row, col = len(s), len(t)

        if col > row:
            return 0

        dp = [
            [0 for _ in range(col + 1)]
            for _ in range(row + 1)
        ]

        for r in range(row + 1):

            for c in range(col + 1):

                if r == 0 and c == 0:
                    dp[r][c] = 1

                elif r == 0:
                    dp[r][c] = 0

                elif c == 0:
                    dp[r][c] = 1

                else:

                    dp[r][c] = dp[r-1][c]

                    if s[r-1] == t[c-1]:
                        dp[r][c] += dp[r-1][c-1]


        return dp[row][col]



# ==========================
# 测试代码
# ==========================

def test_num_distinct():

    solution = Solution()


    test_cases = [

        # Example 1
        (
            "rabbbit",
            "rabbit",
            3
        ),


        # Example 2
        (
            "babgbag",
            "bag",
            5
        ),


        # s == t
        (
            "abc",
            "abc",
            1
        ),


        # t为空字符串(额外边界测试)
        (
            "abc",
            "",
            1
        ),


        # t长度大于s
        (
            "abc",
            "abcd",
            0
        ),


        # 完全不匹配
        (
            "abc",
            "d",
            0
        ),


        # 单字符重复
        (
            "aaa",
            "a",
            3
        ),


        (
            "aaa",
            "aa",
            3
        ),


        (
            "aaaa",
            "aa",
            6
        ),


        # 多重复字符
        (
            "babgbag",
            "bg",
            4
        ),


        # 复杂情况
        (
            "pineapplepenapple",
            "apple",
            3
        )
    ]



    for s, t, expected in test_cases:

        result = solution.numDistinct(
            s,
            t
        )


        print(
            "Input:"
        )

        print(
            f"s = {s}, t = {t}"
        )

        print(
            f"Output = {result}"
        )

        print(
            f"Expected = {expected}"
        )

        print("----------------------")


        assert result == expected, (
            f"Test failed!\n"
            f"s={s}\n"
            f"t={t}\n"
            f"Expected={expected}\n"
            f"Got={result}"
        )


    print(
        "All numDistinct tests passed!"
    )



# ==========================
# 执行测试
# ==========================

if __name__ == "__main__":
    test_num_distinct()