# =========================
# 被测试函数
# =========================

def is_palindrome(x: int) -> bool:

    if x < 0 or (x % 10 == 0 and x != 0):

        return False


    reversed_half = 0


    while x > reversed_half:

        reversed_half = (
            reversed_half * 10
            + x % 10
        )

        x //= 10


    return (
        x == reversed_half
        or x == reversed_half // 10
    )



def is_palindrome_string_conversion(x: int) -> bool:

    s = str(x)

    return s == s[::-1]



def is_palindrome_full_reversal(x: int) -> bool:

    if x < 0:

        return False


    original = x

    reversed_num = 0


    while x > 0:

        reversed_num = (
            reversed_num * 10
            + x % 10
        )

        x //= 10


    return original == reversed_num



def is_palindrome_recursive(x: int) -> bool:

    if x < 0:

        return False


    def get_digit_count(num):

        if num == 0:

            return 1


        count = 0


        while num > 0:

            count += 1

            num //= 10


        return count



    def helper(num, digits):

        if digits <= 1:

            return True


        first_digit = (
            num //
            (10 ** (digits - 1))
        )


        last_digit = num % 10


        if first_digit != last_digit:

            return False


        middle = (
            num %
            (10 ** (digits - 1))
        ) // 10


        return helper(
            middle,
            digits - 2
        )


    return helper(
        x,
        get_digit_count(x)
    )



def is_palindrome_list_approach(x: int) -> bool:

    if x < 0:

        return False


    digits = []

    temp = x


    if temp == 0:

        return True


    while temp > 0:

        digits.append(
            temp % 10
        )

        temp //= 10


    left = 0

    right = len(digits)-1


    while left < right:

        if digits[left] != digits[right]:

            return False


        left += 1

        right -= 1


    return True



# =========================
# 测试代码
# =========================

def test_palindrome():


    test_cases = [

        # Example 1

        (
            121,
            True
        ),


        # Example 2

        (
            -121,
            False
        ),


        # Example 3

        (
            10,
            False
        ),


        # 单位数

        (
            7,
            True
        ),


        # 0

        (
            0,
            True
        ),


        # 偶数长度回文

        (
            1221,
            True
        ),


        # 奇数长度回文

        (
            12321,
            True
        ),


        # 非回文

        (
            12345,
            False
        ),


        # 尾部0

        (
            120,
            False
        ),


        # 大数字

        (
            2147447412,
            True
        ),


        # 最大int附近

        (
            2147483647,
            False
        ),


        # 多个相同数字

        (
            99999,
            True
        ),


        (
            99998,
            False
        )

    ]



    methods = [

        is_palindrome,

        is_palindrome_string_conversion,

        is_palindrome_full_reversal,

        is_palindrome_recursive,

        is_palindrome_list_approach

    ]



    for num, expected in test_cases:


        print(
            "\nTesting:",
            num
        )


        results = []


        for method in methods:


            result = method(num)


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



        # 五种算法结果一致

        assert len(
            set(results)
        ) == 1



    # =========================
    # 随机测试
    # =========================

    import random


    print(
        "\nRandom testing..."
    )


    for _ in range(1000):


        num = random.randint(
            -1000000,
            1000000
        )


        results = [

            method(num)

            for method in methods

        ]


        assert len(
            set(results)
        ) == 1



    print(
        "\nAll palindrome tests passed!"
    )



# =========================
# 执行测试
# =========================

if __name__ == "__main__":

    test_palindrome()