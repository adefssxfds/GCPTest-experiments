from typing import List
import random


# =========================
# 被测试函数
# =========================

def plus_one(digits: List[int]) -> List[int]:

    for i in range(
        len(digits)-1,
        -1,
        -1
    ):

        if digits[i] < 9:

            digits[i] += 1

            return digits


        digits[i] = 0


    return [1] + digits



def plus_one_alternative(
    digits: List[int]
) -> List[int]:

    carry = 1

    result = digits[:]


    for i in range(
        len(result)-1,
        -1,
        -1
    ):

        total = (
            result[i]
            +
            carry
        )


        result[i] = total % 10

        carry = total // 10


        if carry == 0:

            break



    if carry > 0:

        return [carry] + result


    return result



def plus_one_string_conversion(
    digits: List[int]
) -> List[int]:

    num = int(
        ''.join(
            map(
                str,
                digits
            )
        )
    )


    num += 1


    return [
        int(d)
        for d in str(num)
    ]



# =========================
# 测试辅助函数
# =========================

def digits_to_int(digits):

    return int(
        ''.join(
            map(
                str,
                digits
            )
        )
    )



# =========================
# 测试代码
# =========================

def test_plus_one():


    test_cases = [

        # Example 1

        (
            [1,2,3],
            [1,2,4]
        ),


        # Example 2

        (
            [4,3,2,1],
            [4,3,2,2]
        ),


        # Example 3

        (
            [9],
            [1,0]
        ),


        # 普通数字

        (
            [1],
            [2]
        ),


        (
            [8],
            [9]
        ),


        # 最后一位进位

        (
            [1,9],
            [2,0]
        ),


        # 多位连续进位

        (
            [1,9,9],
            [2,0,0]
        ),


        # 全9

        (
            [9,9,9],
            [1,0,0,0]
        ),


        # 中间9

        (
            [2,9,8],
            [2,9,9]
        ),


        # 最大边界

        (
            [9]*100,
            [1]+[0]*100
        )

    ]



    methods = [

        plus_one,

        plus_one_alternative,

        plus_one_string_conversion

    ]



    for digits, expected in test_cases:


        print(
            "\nTesting:",
            digits
        )


        results = []


        for method in methods:


            # 避免不同方法修改同一数组

            test_digits = digits.copy()


            result = method(
                test_digits
            )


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



        # 三种方法一致

        assert len(
            set(
                tuple(r)
                for r in results
            )
        ) == 1



    # =========================
    # 随机测试
    # =========================

    print(
        "\nRandom testing..."
    )


    for _ in range(1000):


        length = random.randint(
            1,
            20
        )


        digits = [
            random.randint(0,9)
            for _ in range(length)
        ]


        # 保证无前导0

        if digits[0] == 0:

            digits[0] = random.randint(
                1,
                9
            )


        expected = [
            int(x)
            for x in str(
                digits_to_int(digits)+1
            )
        ]



        for method in methods:


            result = method(
                digits.copy()
            )


            assert result == expected



    print(
        "\nAll plus one tests passed!"
    )



# =========================
# 执行测试
# =========================

if __name__ == "__main__":

    test_plus_one()