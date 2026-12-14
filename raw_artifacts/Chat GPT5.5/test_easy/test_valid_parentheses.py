from typing import Dict


# =========================
# 被测试函数
# =========================

def is_valid(s: str) -> bool:

    if not s:
        return True


    stack = []


    bracket_map = {

        ')': '(',

        '}': '{',

        ']': '['

    }


    for char in s:


        if char in bracket_map:


            if (
                not stack
                or stack.pop()
                != bracket_map[char]
            ):

                return False


        else:

            stack.append(char)



    return len(stack) == 0



def is_valid_optimized(s: str) -> bool:


    if len(s) % 2 == 1:

        return False


    stack = []


    pairs = {

        '(' : ')',

        '{' : '}',

        '[' : ']'

    }


    for char in s:


        if char in pairs:

            stack.append(char)


        else:

            if (
                not stack
                or pairs[stack.pop()]
                != char
            ):

                return False



    return len(stack) == 0



def is_valid_counter(s: str) -> bool:


    counter = 0


    for char in s:


        if char == '(':

            counter += 1


        elif char == ')':

            counter -= 1


            if counter < 0:

                return False



    return counter == 0



# =========================
# 测试代码
# =========================

def test_is_valid():


    # 通用括号测试

    test_cases = [

        # Example 1

        (
            "()",
            True
        ),


        # Example 2

        (
            "()[]{}",
            True
        ),


        # Example 3

        (
            "(]",
            False
        ),


        # 空字符串

        (
            "",
            True
        ),


        # 单括号

        (
            "(",
            False
        ),


        (
            ")",
            False
        ),


        # 简单嵌套

        (
            "{[]}",
            True
        ),


        (
            "([{}])",
            True
        ),


        # 顺序错误

        (
            "([)]",
            False
        ),


        (
            "{[}]",
            False
        ),


        # 多余右括号

        (
            "())",
            False
        ),


        (
            "(()",
            False
        ),


        # 连续括号

        (
            "((()))",
            True
        ),


        (
            "((())",
            False
        ),


        # 混合复杂情况

        (
            "({[]})[]{}",
            True
        ),


        (
            "({[)]})",
            False
        )

    ]



    methods = [

        is_valid,

        is_valid_optimized

    ]



    for s, expected in test_cases:


        print(
            "\nTesting:",
            s
        )


        results = []


        for method in methods:


            result = method(s)


            results.append(result)


            print(
                method.__name__,
                "=>",
                result
            )


            assert result == expected, (

                f"{method.__name__} failed: "

                f"expected {expected}, "

                f"got {result}"

            )



        # 两个栈方法结果一致

        assert len(
            set(results)
        ) == 1



    # =========================
    # 测试 counter 方法
    # =========================

    counter_cases = [

        (
            "()",
            True
        ),

        (
            "(())",
            True
        ),

        (
            "(()())",
            True
        ),

        (
            "(",
            False
        ),

        (
            ")(",
            False
        ),

        (
            "())",
            False
        ),

        (
            "(()",
            False
        )

    ]



    print(
        "\nTesting counter method..."
    )



    for s, expected in counter_cases:


        result = is_valid_counter(s)


        print(
            s,
            "=>",
            result
        )


        assert result == expected



    # =========================
    # 长字符串测试
    # =========================

    print(
        "\nTesting large input..."
    )


    long_valid = (
        "(" * 5000
        +
        ")" * 5000
    )


    long_invalid = (
        "(" * 5000
        +
        ")" * 4999
    )


    assert is_valid(
        long_valid
    )


    assert is_valid_optimized(
        long_valid
    )


    assert not is_valid(
        long_invalid
    )


    assert not is_valid_optimized(
        long_invalid
    )



    print(
        "\nAll valid parentheses tests passed!"
    )



# =========================
# 执行测试
# =========================

if __name__ == "__main__":

    test_is_valid()