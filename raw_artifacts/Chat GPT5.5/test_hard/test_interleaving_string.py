class Solution(object):

    def isInterleave(self, s1, s2, s3):

        if len(s3) != len(s1) + len(s2):
            return False


        dp = [
            [False for _ in range(len(s2) + 1)]
            for _ in range(len(s1) + 1)
        ]


        for row in range(len(s1) + 1):

            for col in range(len(s2) + 1):

                if row == 0 and col == 0:

                    dp[row][col] = True


                elif row == 0:

                    dp[row][col] = (
                        dp[row][col - 1]
                        and
                        s2[col - 1] == s3[row + col - 1]
                    )


                elif col == 0:

                    dp[row][col] = (
                        dp[row - 1][col]
                        and
                        s1[row - 1] == s3[row + col - 1]
                    )


                else:

                    dp[row][col] = (

                        (
                            dp[row][col - 1]
                            and
                            s2[col - 1] == s3[row + col - 1]
                        )

                        or

                        (
                            dp[row - 1][col]
                            and
                            s1[row - 1] == s3[row + col - 1]
                        )

                    )


        return dp[len(s1)][len(s2)]



# ==========================
# 测试代码
# ==========================

def test_is_interleave():


    solution = Solution()


    test_cases = [

        # Example 1
        (
            "aabcc",
            "dbbca",
            "aadbbcbcac",
            True
        ),


        # Example 2
        (
            "aabcc",
            "dbbca",
            "aadbbbaccc",
            False
        ),


        # 两个字符串为空
        (
            "",
            "",
            "",
            True
        ),


        # s1为空
        (
            "",
            "abc",
            "abc",
            True
        ),


        # s2为空
        (
            "abc",
            "",
            "abc",
            True
        ),


        # 长度不匹配
        (
            "abc",
            "def",
            "abcdefg",
            False
        ),


        # 简单交错
        (
            "a",
            "b",
            "ab",
            True
        ),


        (
            "a",
            "b",
            "ba",
            True
        ),


        # 无法组成
        (
            "a",
            "b",
            "aa",
            False
        ),


        # 重复字符
        (
            "aaa",
            "aaa",
            "aaaaaa",
            True
        ),


        # 复杂重复情况
        (
            "abc",
            "abc",
            "aabbcc",
            True
        ),


        # 字符顺序错误
        (
            "abc",
            "def",
            "abcfde",
            False
        ),


        # 长字符串测试
        (
            "leetcode",
            "python",
            "lpeeytchoodne",
            True
        )
    ]



    for s1, s2, s3, expected in test_cases:


        result = solution.isInterleave(
            s1,
            s2,
            s3
        )


        print(
            f"s1 = {s1}"
        )

        print(
            f"s2 = {s2}"
        )

        print(
            f"s3 = {s3}"
        )

        print(
            f"Output   : {result}"
        )

        print(
            f"Expected : {expected}"
        )

        print("------------------------")


        assert result == expected, (

            f"Test failed!\n"
            f"s1={s1}\n"
            f"s2={s2}\n"
            f"s3={s3}\n"
            f"Expected={expected}\n"
            f"Got={result}"

        )


    print(
        "All isInterleave tests passed!"
    )



# ==========================
# 运行测试
# ==========================

if __name__ == "__main__":

    test_is_interleave()