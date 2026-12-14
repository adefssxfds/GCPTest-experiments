# ==========================
# Solution
# ==========================

class Solution(object):

    def isMatch(self, s, p):


        if len(p) == 0:

            return len(s) == 0



        dp = [

            [False for _ in range(len(p)+1)]

            for _ in range(len(s)+1)

        ]



        # 空字符串匹配空模式

        dp[0][0] = True



        # 空字符串匹配 ****

        for j in range(1, len(p)+1):

            if p[j-1] == '*':  

                dp[0][j] = dp[0][j-1]



        for i in range(1, len(s)+1):


            for j in range(1, len(p)+1):


                # 普通字符或者 ?

                if (
                    s[i-1] == p[j-1]
                    or p[j-1] == '?'
                ):

                    dp[i][j] = dp[i-1][j-1]



                # *

                elif p[j-1] == '*':


                    # 
                    # 1. * 匹配空字符
                    # 2. * 匹配多个字符
                    #

                    dp[i][j] = (

                        dp[i][j-1]

                        or

                        dp[i-1][j]

                    )



                else:

                    dp[i][j] = False



        return dp[len(s)][len(p)]





# ==========================
# 测试代码
# ==========================

def test_isMatch():


    solution = Solution()



    test_cases = [


        # Example 1

        {
            "s":
            "aa",

            "p":
            "a",

            "expected":
            False
        },



        # Example 2

        {
            "s":
            "aa",

            "p":
            "*",

            "expected":
            True
        },



        # Example 3

        {
            "s":
            "cb",

            "p":
            "?a",

            "expected":
            False
        },



        # ?匹配单字符

        {
            "s":
            "abc",

            "p":
            "a?c",

            "expected":
            True
        },



        # 多个*

        {
            "s":
            "abcdef",

            "p":
            "a*f",

            "expected":
            True
        },



        # *匹配空

        {
            "s":
            "abc",

            "p":
            "abc*",

            "expected":
            True
        },



        # 空字符串匹配*

        {
            "s":
            "",

            "p":
            "*",

            "expected":
            True
        },



        # 空字符串匹配多个*

        {
            "s":
            "",

            "p":
            "***",

            "expected":
            True
        },



        # 空字符串无法匹配普通字符

        {
            "s":
            "",

            "p":
            "a",

            "expected":
            False
        },



        # 复杂匹配

        {
            "s":
            "adceb",

            "p":
            "*a*b",

            "expected":
            True
        },



        # 复杂失败

        {
            "s":
            "acdcb",

            "p":
            "a*c?b",

            "expected":
            False
        },



        # 全部匹配

        {
            "s":
            "hello",

            "p":
            "hello",

            "expected":
            True
        },



        # 大量字符

        {
            "s":
            "mississippi",

            "p":
            "m*iss*",

            "expected":
            True
        }

    ]



    for case in test_cases:


        s = case["s"]

        p = case["p"]

        expected = case["expected"]



        result = solution.isMatch(
            s,
            p
        )



        print(
            f"s={s!r}, "
            f"p={p!r}, "
            f"Output={result}, "
            f"Expected={expected}"
        )



        assert result == expected, (

            f"Test failed!\n"
            f"s={s}\n"
            f"p={p}\n"
            f"Expected={expected}\n"
            f"Got={result}"

        )



    print(
        "\nAll test cases passed!"
    )





# ==========================
# 运行测试
# ==========================

if __name__ == "__main__":

    test_isMatch()