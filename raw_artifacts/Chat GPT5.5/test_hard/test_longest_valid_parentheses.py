class Solution(object):

    def longestValidParentheses(self, s):

        stack = [-1]
        result = 0


        for index in range(len(s)):

            if s[index] == '(':

                stack.append(index)


            else:

                currIndex = stack.pop()


                if currIndex == -1:

                    stack.append(index)

                else:

                    result = max(
                        result,
                        index - currIndex + 1
                    )


        return result



# ==========================
# 测试代码
# ==========================

def test_longest_valid_parentheses():


    solution = Solution()


    test_cases = [

        # Example 1
        (
            "(()",
            2
        ),


        # Example 2
        (
            ")()())",
            4
        ),


        # Example 3
        (
            "",
            0
        ),


        # 单个左括号
        (
            "(",
            0
        ),


        # 单个右括号
        (
            ")",
            0
        ),


        # 完全匹配
        (
            "()",
            2
        ),


        (
            "()()",
            4
        ),


        # 完全嵌套
        (
            "(())",
            4
        ),


        (
            "((()))",
            6
        ),


        # 全部无效
        (
            "))))",
            0
        ),


        (
            "((((",
            0
        ),


        # 多段有效括号
        (
            "()(()",
            2
        ),


        (
            "()()(()())",
            10
        ),


        # 有效区间被分割
        (
            ")()())()()(",
            4
        ),


        # 复杂嵌套
        (
            "()(())",
            6
        ),


        # 长字符串
        (
            "((())())",
            8
        )
    ]



    for s, expected in test_cases:


        result = solution.longestValidParentheses(
            s
        )


        print(
            f"Input: {s}"
        )

        print(
            f"Output: {result}"
        )

        print(
            f"Expected: {expected}"
        )

        print("------------------------")


        assert result == expected, (

            f"Test failed!\n"
            f"s={s}\n"
            f"Expected={expected}\n"
            f"Got={result}"

        )


    print(
        "All longestValidParentheses tests passed!"
    )



# ==========================
# 运行测试
# ==========================

if __name__ == "__main__":

    test_longest_valid_parentheses()