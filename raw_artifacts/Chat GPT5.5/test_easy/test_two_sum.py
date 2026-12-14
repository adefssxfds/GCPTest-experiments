from typing import List


# =========================
# 被测试函数
# =========================

def two_sum(nums: List[int], target: int) -> List[int]:

    seen_numbers = {}


    for current_index, current_number in enumerate(nums):

        complement = target - current_number


        if complement in seen_numbers:

            return [
                seen_numbers[complement],
                current_index
            ]


        seen_numbers[current_number] = current_index


    raise ValueError(
        "No valid solution found"
    )



def two_sum_brute_force(nums: List[int], target: int) -> List[int]:

    n = len(nums)


    for i in range(n):

        for j in range(
            i + 1,
            n
        ):

            if nums[i] + nums[j] == target:

                return [
                    i,
                    j
                ]


    raise ValueError(
        "No valid solution found"
    )



# =========================
# 测试辅助函数
# =========================

def verify_result(
    nums,
    target,
    result
):

    """
    验证返回的索引是否正确
    """

    assert len(result) == 2


    i, j = result


    assert i != j


    assert 0 <= i < len(nums)

    assert 0 <= j < len(nums)


    assert nums[i] + nums[j] == target



# =========================
# 测试代码
# =========================

def test_two_sum():


    test_cases = [

        # Example

        (
            [
                2,
                7,
                11,
                15
            ],
            9,
            [
                0,
                1
            ]
        ),


        # 简单情况

        (
            [
                3,
                2,
                4
            ],
            6,
            [
                1,
                2
            ]
        ),


        # 重复数字

        (
            [
                3,
                3
            ],
            6,
            [
                0,
                1
            ]
        ),


        # 负数

        (
            [
                -1,
                -2,
                -3,
                -4,
                -5
            ],
            -8,
            [
                2,
                4
            ]
        ),


        # 正负混合

        (
            [
                -10,
                7,
                3,
                5
            ],
            -3,
            [
                0,
                1
            ]
        ),


        # 答案在后面

        (
            [
                1,
                5,
                8,
                12,
                20
            ],
            32,
            [
                3,
                4
            ]
        ),


        # 大数字

        (
            [
                1000000000,
                -1000000000,
                5
            ],
            0,
            [
                0,
                1
            ]
        )

    ]



    methods = [

        two_sum,

        two_sum_brute_force

    ]



    for nums, target, expected in test_cases:


        print(
            "\nTesting:",
            nums,
            "target =",
            target
        )


        results = []


        for method in methods:


            result = method(
                nums,
                target
            )


            results.append(result)


            print(
                method.__name__,
                "=>",
                result
            )


            verify_result(
                nums,
                target,
                result
            )



        # 两个算法结果都正确

        assert all(
            nums[r[0]] + nums[r[1]] == target
            for r in results
        )



    # =========================
    # 随机测试
    # =========================

    import random


    print(
        "\nTesting random cases..."
    )


    for _ in range(1000):


        nums = [

            random.randint(
                -1000,
                1000
            )

            for _ in range(
                random.randint(
                    2,
                    100
                )
            )

        ]


        # 随机制造唯一答案

        i, j = random.sample(
            range(len(nums)),
            2
        )


        target = nums[i] + nums[j]


        result1 = two_sum(
            nums,
            target
        )


        result2 = two_sum_brute_force(
            nums,
            target
        )


        verify_result(
            nums,
            target,
            result1
        )


        verify_result(
            nums,
            target,
            result2
        )



    # =========================
    # 大规模性能测试
    # =========================

    print(
        "\nTesting large input..."
    )


    nums = list(
        range(10000)
    )


    target = 19997


    result = two_sum(
        nums,
        target
    )


    verify_result(
        nums,
        target,
        result
    )


    print(
        "Large input passed"
    )



    print(
        "\nAll two sum tests passed!"
    )



# =========================
# 执行测试
# =========================

if __name__ == "__main__":

    test_two_sum()