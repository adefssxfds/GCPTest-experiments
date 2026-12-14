import math


# ==============================
# Solution
# ==============================

class Solution(object):

    def generateParenthesis(self, n):

        result = []


        def backtracking(S, left, right):

            if len(S) == 2*n:
                result.append(S)
                return


            if left < n:
                backtracking(
                    S + '(',
                    left + 1,
                    right
                )


            if right < left:
                backtracking(
                    S + ')',
                    left,
                    right + 1
                )


        backtracking('', 0, 0)

        return result



# ==============================
# 辅助函数
# ==============================

def normalize(result):

    """
    排序，解决返回顺序不同
    """

    return sorted(result)



def is_valid_parentheses(s):

    """
    判断括号是否合法
    """

    count = 0


    for char in s:

        if char == '(':
            count += 1

        else:
            count -= 1


        if count < 0:
            return False


    return count == 0



def catalan(n):

    """
    第n个Catalan数:
    Cn = (2n)!/(n!(n+1)!)
    """

    return (
        math.factorial(2*n)
        //
        (
            math.factorial(n)
            *
            math.factorial(n+1)
        )
    )



# ==============================
# 测试代码
# ==============================

def test_generate_parenthesis():

    solution = Solution()



    test_cases = [

        # Example 1
        {
            "n": 3,
            "expected": [
                "((()))",
                "(()())",
                "(())()",
                "()(())",
                "()()()"
            ]
        },


        # Example 2
        {
            "n": 1,
            "expected": [
                "()"
            ]
        },


        # n=2
        {
            "n": 2,
            "expected": [
                "(())",
                "()()"
            ]
        },


        # n=4
        {
            "n": 4,
            "expected_count": 14
        }

    ]



    for case in test_cases:


        n = case["n"]


        result = solution.generateParenthesis(n)



        print("======================")
        print("n =", n)
        print("Output count =", len(result))



        # 检查数量

        assert len(result) == catalan(n), (

            f"\nCount error!\n"
            f"n={n}\n"
            f"expected={catalan(n)}\n"
            f"got={len(result)}"

        )



        # 检查合法性

        for item in result:

            assert is_valid_parentheses(item), (

                f"\nInvalid parentheses!\n"
                f"{item}"

            )



        # 如果有固定答案，比较内容

        if "expected" in case:


            expected = normalize(
                case["expected"]
            )


            result_sorted = normalize(result)



            assert result_sorted == expected, (

                "\nTest Failed!\n"
                f"n={n}\n"
                f"expected={expected}\n"
                f"got={result_sorted}"

            )



    print("Fixed tests passed!")



    # ==============================
    # n=5~8压力测试
    # ==============================

    for n in range(5,9):


        result = solution.generateParenthesis(n)



        expected_count = catalan(n)



        print(
            f"n={n}, count={len(result)}"
        )



        assert len(result) == expected_count, (

            f"\nCatalan count failed!\n"
            f"n={n}\n"
            f"expected={expected_count}\n"
            f"got={len(result)}"

        )


        for item in result:

            assert is_valid_parentheses(item), (

                f"Invalid result for n={n}: {item}"

            )



    print("Large n tests passed!")

    print("\nAll test cases passed!")



# ==============================
# 运行测试
# ==============================

if __name__ == "__main__":
    test_generate_parenthesis()