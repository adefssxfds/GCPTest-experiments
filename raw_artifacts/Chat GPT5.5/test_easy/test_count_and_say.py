# =========================
# 被测试函数
# =========================

def count_and_say(n: int) -> str:

    if n == 1:
        return "1"

    num = "1"

    for count_iter in range(1, n):

        index_i, index_j = 0, 0
        count = 0
        new_num = ""

        while index_j < len(num):

            if num[index_i] != num[index_j]:

                new_num += (
                    str(count)
                    +
                    str(num[index_i])
                )

                count = 0
                index_i = index_j

            else:

                count += 1
                index_j += 1


        if count > 0:
            new_num += (
                str(count)
                +
                str(num[index_i])
            )

        num = new_num


    return num



def count_and_say_cleaner(n: int) -> str:

    if n == 1:
        return "1"

    result = "1"


    for _ in range(n-1):

        new_result = ""

        i = 0


        while i < len(result):

            char = result[i]

            count = 1


            while (
                i + count < len(result)
                and result[i+count] == char
            ):
                count += 1


            new_result += (
                str(count)
                +
                char
            )

            i += count


        result = new_result


    return result



# =========================
# 测试代码
# =========================

def test_count_and_say():


    # 已知正确结果
    test_cases = [

        # Example 1
        (
            4,
            "1211"
        ),

        # Example 2
        (
            1,
            "1"
        ),

        # 连续递推测试
        (
            2,
            "11"
        ),

        (
            3,
            "21"
        ),

        (
            5,
            "111221"
        ),

        (
            6,
            "312211"
        ),

        (
            7,
            "13112221"
        )

    ]


    methods = [

        count_and_say,

        count_and_say_cleaner

    ]


    for n, expected in test_cases:

        print(
            f"\nTesting n={n}"
        )


        results = []


        for method in methods:

            result = method(n)

            results.append(result)


            print(
                method.__name__,
                "=>",
                result
            )


            # 检查结果
            assert result == expected, (
                f"{method.__name__} failed: "
                f"expected {expected}, "
                f"got {result}"
            )


        # 检查两个实现一致
        assert len(set(results)) == 1, (
            "Different implementations "
            "returned different results"
        )


    # =========================
    # 最大约束测试 n=30
    # =========================

    print(
        "\nTesting maximum constraint n=30"
    )


    result1 = count_and_say(30)

    result2 = count_and_say_cleaner(30)


    assert result1 == result2


    assert isinstance(
        result1,
        str
    )


    assert len(result1) > 0


    print(
        "n=30 length:",
        len(result1)
    )


    print(
        "\nAll count and say tests passed!"
    )



# =========================
# 执行测试
# =========================

if __name__ == "__main__":

    test_count_and_say()