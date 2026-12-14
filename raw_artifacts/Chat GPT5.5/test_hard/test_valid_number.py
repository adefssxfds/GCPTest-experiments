# ==========================
# Solution
# ==========================

class Solution(object):

    def isNumber(self, s):

        s = s.strip()


        if not s:

            return False



        seen_digit = False

        seen_dot = False

        seen_e = False

        digit_after_e = True



        for i, ch in enumerate(s):


            # 数字

            if ch.isdigit():

                seen_digit = True


                if seen_e:

                    digit_after_e = True



            # 小数点

            elif ch == '.':


                # e 后不能出现小数点

                if seen_dot or seen_e:

                    return False


                seen_dot = True



            # 科学计数法

            elif ch == 'e' or ch == 'E':


                # e只能出现一次

                if seen_e or not seen_digit:

                    return False


                seen_e = True

                digit_after_e = False



            # 符号

            elif ch == '+' or ch == '-':


                # 符号只能出现在开头或者e/E后面

                if (
                    i != 0
                    and s[i-1] != 'e'
                    and s[i-1] != 'E'
                ):

                    return False



            # 其他字符

            else:

                return False



        return seen_digit and digit_after_e




# ==========================
# 测试代码
# ==========================

def test_isNumber():


    solution = Solution()



    test_cases = [


        # 合法整数

        {
            "s": "2",
            "expected": True
        },


        {
            "s": "0089",
            "expected": True
        },


        {
            "s": "-0",
            "expected": True
        },


        {
            "s": "+3",
            "expected": True
        },


        # 合法小数

        {
            "s": "-0.1",
            "expected": True
        },


        {
            "s": "+3.14",
            "expected": True
        },


        {
            "s": "4.",
            "expected": True
        },


        {
            "s": "-.9",
            "expected": True
        },


        {
            "s": ".1",
            "expected": True
        },


        # 科学计数法

        {
            "s": "2e10",
            "expected": True
        },


        {
            "s": "-90E3",
            "expected": True
        },


        {
            "s": "3e+7",
            "expected": True
        },


        {
            "s": "+6e-1",
            "expected": True
        },


        {
            "s": "53.5e93",
            "expected": True
        },


        {
            "s": "-123.456e789",
            "expected": True
        },


        # 非法字符

        {
            "s": "abc",
            "expected": False
        },


        {
            "s": "1a",
            "expected": False
        },


        {
            "s": "e3",
            "expected": False
        },


        {
            "s": "1e",
            "expected": False
        },


        {
            "s": "99e2.5",
            "expected": False
        },


        {
            "s": "--6",
            "expected": False
        },


        {
            "s": "-+3",
            "expected": False
        },


        {
            "s": "95a54e53",
            "expected": False
        },


        # 边界情况

        {
            "s": "",
            "expected": False
        },


        {
            "s": " ",
            "expected": False
        },


        {
            "s": ".",
            "expected": False
        },


        {
            "s": "e",
            "expected": False
        },


        {
            "s": "+.",
            "expected": False
        },


        {
            "s": "6e6.5",
            "expected": False
        },


        {
            "s": " 0 ",
            "expected": True
        }

    ]



    for case in test_cases:


        s = case["s"]

        expected = case["expected"]


        result = solution.isNumber(s)



        print(
            f"Input: {s!r}, "
            f"Output: {result}, "
            f"Expected: {expected}"
        )



        assert result == expected, (

            f"Test failed!\n"
            f"Input:{s!r}\n"
            f"Expected:{expected}\n"
            f"Got:{result}"
        )



    print(
        "\nAll test cases passed!"
    )




# ==========================
# 运行测试
# ==========================

if __name__ == "__main__":

    test_isNumber()