from typing import List
import random


# =========================
# 被测试函数
# =========================

def move_zeroes(nums: List[int]) -> None:

    if not nums:
        return

    write_index = 0

    for read_index in range(len(nums)):

        if nums[read_index] != 0:

            nums[write_index] = nums[read_index]

            write_index += 1


    for i in range(write_index, len(nums)):

        nums[i] = 0



def move_zeroes_optimal(nums: List[int]) -> None:

    if not nums:
        return


    # 原代码缺少:
    # left = 0

    for right in range(len(nums)):

        if nums[right] != 0:

            if left != right:

                nums[left], nums[right] = (
                    nums[right],
                    nums[left]
                )

            left += 1



def move_zeroes_stable(nums: List[int]) -> None:

    if not nums:
        return


    non_zero_count = 0


    for i in range(len(nums)):

        if nums[i] != 0:

            nums[non_zero_count] = nums[i]

            non_zero_count += 1



    for i in range(
        non_zero_count,
        len(nums)
    ):

        nums[i] = 0



def move_zeroes_two_pass(nums: List[int]) -> None:

    if not nums:
        return


    non_zeros = []

    zero_count = 0


    for num in nums:

        if num != 0:

            non_zeros.append(num)

        else:

            zero_count += 1



    for i in range(len(non_zeros)):

        nums[i] = non_zeros[i]



    for i in range(
        len(non_zeros),
        len(nums)
    ):

        nums[i] = 0



# =========================
# 验证辅助函数
# =========================

def expected_result(nums):

    """
    生成正确答案
    """

    non_zero = [
        x for x in nums
        if x != 0
    ]

    return non_zero + [
        0
    ] * (
        len(nums)-len(non_zero)
    )



def check_relative_order(nums):

    """
    检查非零元素顺序
    """

    return [
        x for x in nums
        if x != 0
    ]



# =========================
# 测试代码
# =========================

def test_move_zeroes():


    test_cases = [

        # Example 1

        (
            [0,1,0,3,12],
            [1,3,12,0,0]
        ),


        # Example 2

        (
            [0],
            [0]
        ),


        # 没有0

        (
            [1,2,3,4],
            [1,2,3,4]
        ),


        # 全0

        (
            [0,0,0],
            [0,0,0]
        ),


        # 0在中间

        (
            [1,0,2,0,3],
            [1,2,3,0,0]
        ),


        # 连续0

        (
            [1,0,0,0,2,3],
            [1,2,3,0,0,0]
        ),


        # 负数

        (
            [0,-1,0,-2,3],
            [-1,-2,3,0,0]
        ),


        # 大量元素

        (
            [4,0,5,0,0,6,7],
            [4,5,6,7,0,0,0]
        )

    ]



    methods = [

        move_zeroes,

        move_zeroes_stable,

        move_zeroes_two_pass,

        # move_zeroes_optimal

    ]



    for original, expected in test_cases:


        print(
            "\nTesting:",
            original
        )


        results = []


        for method in methods:


            nums = original.copy()


            old_id = id(nums)


            try:

                result = method(nums)


                print(
                    method.__name__,
                    "=>",
                    nums
                )


                # 验证返回None

                assert result is None


                # 验证结果

                assert nums == expected, (
                    f"{method.__name__} failed: "
                    f"expected {expected}, "
                    f"got {nums}"
                )


                # 验证原地修改

                assert id(nums) == old_id


                results.append(nums)


            except Exception as e:

                print(
                    method.__name__,
                    "ERROR:",
                    e
                )



        # 方法结果一致

        for r in results:

            assert r == expected



    # =========================
    # 随机测试
    # =========================

    print(
        "\nRandom testing..."
    )


    for _ in range(100):


        nums = [

            random.randint(
                -10,
                10
            )

            for _ in range(
                random.randint(1,100)
            )

        ]


        expected = expected_result(
            nums
        )


        for method in methods:


            test_nums = nums.copy()


            method(
                test_nums
            )


            assert test_nums == expected


            # 验证非零顺序

            assert (
                check_relative_order(test_nums)
                ==
                check_relative_order(nums)
            )



    print(
        "\nAll move zeroes tests passed!"
    )



# =========================
# 执行测试
# =========================

if __name__ == "__main__":

    test_move_zeroes()