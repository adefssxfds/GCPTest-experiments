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
                        dp[row][col - 1] and
                        s2[col - 1] == s3[row + col - 1]
                    )

                elif col == 0:
                    dp[row][col] = (
                        dp[row - 1][col] and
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
# 测试函数
# ==========================

def run_test(s1, s2, s3, expected):

    solution = Solution()

    result = solution.isInterleave(
        s1,
        s2,
        s3
    )

    print("=" * 60)

    print("s1 =", s1)
    print("s2 =", s2)
    print("s3 =", s3)

    print("Expected:", expected)
    print("Output:", result)

    if result == expected:
        print("✅ Test Passed")
    else:
        print("❌ Test Failed")



# ==========================
# 测试案例
# ==========================

tests = [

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


    # Example 3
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
        "a",
        "b",
        "abc",
        False
    ),


    # 简单交错
    (
        "abc",
        "def",
        "adbcef",
        True
    ),


    # 顺序错误
    (
        "abc",
        "def",
        "abdfec",
        False
    ),


    # 重复字符情况
    (
        "aa",
        "ab",
        "aaba",
        True
    ),


    # 多种路径选择
    (
        "abc",
        "abc",
        "aabbcc",
        True
    ),


    # 只有一种组合失败
    (
        "abc",
        "abc",
        "acbbca",
        False
    ),


    # 较长测试
    (
        "aaaaaaaaaa",
        "aaaaaaaaaa",
        "aaaaaaaaaaaaaaaaaaaa",
        True
    )

]


# ==========================
# 执行测试
# ==========================

for case in tests:

    run_test(
        case[0],
        case[1],
        case[2],
        case[3]
    )