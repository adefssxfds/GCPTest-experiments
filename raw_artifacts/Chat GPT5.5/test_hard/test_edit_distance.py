class Solution(object):

    def minDistance(self, word1, word2):

        m, n = len(word1), len(word2)

        dp = [
            [0 for _ in range(n + 1)]
            for _ in range(m + 1)
        ]


        for index_i in range(m + 1):

            for index_j in range(n + 1):

                if index_i == 0:
                    dp[index_i][index_j] = index_j

                elif index_j == 0:
                    dp[index_i][index_j] = index_i

                elif word1[index_i-1] == word2[index_j-1]:

                    dp[index_i][index_j] = (
                        dp[index_i-1][index_j-1]
                    )

                else:

                    dp[index_i][index_j] = (
                        1 +
                        min(
                            dp[index_i-1][index_j],     # 删除
                            dp[index_i-1][index_j-1],   # 替换
                            dp[index_i][index_j-1]      # 插入
                        )
                    )

        return dp[m][n]



# ==========================
# 测试代码
# ==========================

def test_min_distance():

    solution = Solution()


    test_cases = [

        # Example 1
        (
            "horse",
            "ros",
            3
        ),


        # Example 2
        (
            "intention",
            "execution",
            5
        ),


        # 两个字符串相同
        (
            "abc",
            "abc",
            0
        ),


        # 一个为空
        (
            "",
            "abc",
            3
        ),


        (
            "abc",
            "",
            3
        ),


        # 都为空
        (
            "",
            "",
            0
        ),


        # 单字符替换
        (
            "a",
            "b",
            1
        ),


        # 单字符相同
        (
            "a",
            "a",
            0
        ),


        # 插入操作
        (
            "abc",
            "abcd",
            1
        ),


        # 删除操作
        (
            "abcd",
            "abc",
            1
        ),


        # 多次替换
        (
            "abc",
            "xyz",
            3
        ),


        # 经典测试
        (
            "kitten",
            "sitting",
            3
        ),


        # 长字符串
        (
            "algorithm",
            "altruistic",
            6
        )
    ]



    for word1, word2, expected in test_cases:

        result = solution.minDistance(
            word1,
            word2
        )


        print(
            f"word1 = {word1}, word2 = {word2}"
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
            f"word1={word1}\n"
            f"word2={word2}\n"
            f"Expected={expected}\n"
            f"Got={result}"
        )


    print(
        "All minDistance tests passed!"
    )



# ==========================
# 运行测试
# ==========================

if __name__ == "__main__":
    test_min_distance()