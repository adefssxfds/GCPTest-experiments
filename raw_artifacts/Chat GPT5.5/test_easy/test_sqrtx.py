# =========================
# 被测试函数
# =========================

def my_sqrt(x: int) -> int:

    if x < 2:
        return x


    left, right = 1, x // 2


    while left <= right:

        mid = (left + right) // 2

        square = mid * mid


        if square == x:

            return mid


        elif square < x:

            left = mid + 1

        else:

            right = mid - 1


    return right



def my_sqrt_newton(x: int) -> int:

    if x < 2:
        return x


    guess = x


    while guess * guess > x:

        guess = (
            guess + x // guess
        ) // 2


    return guess



# =========================
# 测试辅助函数
# =========================

def verify_sqrt_result(x, result):

    """
    验证平方根结果是否合法
    """

    assert result >= 0


    assert result * result <= x


    assert (
        result + 1
    ) * (
        result + 1
    ) > x



# =========================
# 测试代码
# =========================

def test_my_sqrt():


    test_cases = [

        # Example 1

        (
            4,
            2
        ),


        # Example 2

        (
            8,
            2
        ),


        # 边界

        (
            0,
            0
        ),

        (
            1,
            1
        ),


        # 完全平方数

        (
            9,
            3
        ),

        (
            16,
            4
        ),

        (
            100,
            10
        ),


        # 非完全平方数

        (
            15,
            3
        ),

        (
            99,
            9
        ),

        (
            101,
            10
        ),


        # 大数

        (
            2147395600,
            46340
        ),


        # 最大约束

        (
            2**31-1,
            46340
        )

    ]



    methods = [

        my_sqrt,

        my_sqrt_newton

    ]



    for x, expected in test_cases:


        print(
            "\nTesting x =",
            x
        )


        results = []


        for method in methods:


            result = method(x)


            results.append(result)


            print(
                method.__name__,
                "=>",
                result
            )


            # 检查答案

            assert result == expected, (
                f"{method.__name__} failed: "
                f"expected {expected}, "
                f"got {result}"
            )


            # 检查数学性质

            verify_sqrt_result(
                x,
                result
            )



        # 两种算法结果一致

        assert len(
            set(results)
        ) == 1



    # =========================
    # 随机测试
    # =========================

    import random
    import math


    print(
        "\nTesting random cases..."
    )


    for _ in range(1000):


        x = random.randint(
            0,
            2**31-1
        )


        result1 = my_sqrt(x)

        result2 = my_sqrt_newton(x)


        expected = int(
            math.sqrt(x)
        )


        assert result1 == expected

        assert result2 == expected


        verify_sqrt_result(
            x,
            result1
        )



    print(
        "\nAll sqrt tests passed!"
    )



# =========================
# 执行测试
# =========================

if __name__ == "__main__":

    test_my_sqrt()