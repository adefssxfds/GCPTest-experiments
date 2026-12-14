from typing import List
import random


# =========================
# 被测试函数
# =========================

def missing_number(nums: List[int]) -> int:

    n = len(nums)

    expected_sum = n * (n + 1) // 2

    actual_sum = sum(nums)

    return expected_sum - actual_sum



def missing_number_xor(nums: List[int]) -> int:

    result = len(nums)


    for i, num in enumerate(nums):

        result ^= i ^ num


    return result



def missing_number_set(nums: List[int]) -> int:

    n = len(nums)

    expected = set(
        range(n + 1)
    )

    actual = set(nums)


    return list(
        expected - actual
    )[0]



# =========================
# 测试代码
# =========================

def test_missing_number():


    test_cases = [

        # Example 1

        (
            [
                3,
                0,
                1
            ],
            2
        ),


        # Example 2

        (
            [
                0,
                1
            ],
            2
        ),


        # Example 3

        (
            [
                9,
                6,
                4,
                2,
                3,
                5,
                7,
                0,
                1
            ],
            8
        ),


        # 缺失0

        (
            [
                1,
                2,
                3,
                4
            ],
            0
        ),


        # 缺失最大值n

        (
            [
                0,
                1,
                2,
                3
            ],
            4
        ),


        # 最小输入

        (
            [],
            0
        )

    ]



    methods = [

        missing_number,

        missing_number_xor,

        missing_number_set

    ]



    for nums, expected in test_cases:


        print(
            "\nTesting:",
            nums
        )


        results = []


        for method in methods:


            result = method(nums)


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


        # 三种方法结果一致

        assert len(
            set(results)
        ) == 1



    # =========================
    # 随机测试
    # =========================

    print(
        "\nTesting random cases..."
    )


    for _ in range(100):


        n = random.randint(
            1,
            10000
        )


        # 生成完整数组

        nums = list(
            range(n + 1)
        )


        # 随机删除一个数字

        missing = random.randint(
            0,
            n
        )


        nums.remove(
            missing
        )


        # 打乱顺序

        random.shuffle(
            nums
        )



        result1 = missing_number(
            nums
        )

        result2 = missing_number_xor(
            nums
        )

        result3 = missing_number_set(
            nums
        )


        assert result1 == missing

        assert result2 == missing

        assert result3 == missing



    # =========================
    # 最大规模测试
    # =========================

    print(
        "\nTesting large input..."
    )


    n = 10000


    nums = list(
        range(n + 1)
    )


    missing = 5678


    nums.remove(
        missing
    )


    random.shuffle(
        nums
    )


    for method in methods:


        result = method(nums)


        print(
            method.__name__,
            "=>",
            result
        )


        assert result == missing



    print(
        "\nAll missing number tests passed!"
    )



# =========================
# 执行测试
# =========================

if __name__ == "__main__":

    test_missing_number()