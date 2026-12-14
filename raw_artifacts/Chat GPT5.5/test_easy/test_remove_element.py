from typing import List
import random


# =========================
# 被测试函数
# =========================

def remove_element(nums: List[int], val: int) -> int:

    write_index = 0


    for read_index in range(
        len(nums)
    ):

        if nums[read_index] != val:

            nums[write_index] = nums[read_index]

            write_index += 1


    return write_index



# =========================
# 测试代码
# =========================

def test_remove_element():


    test_cases = [

        # Example 1

        (
            [3,2,2,3],
            3,
            2,
            [2,2]
        ),


        # Example 2

        (
            [0,1,2,2,3,0,4,2],
            2,
            5,
            [0,1,3,0,4]
        ),


        # 空数组

        (
            [],
            1,
            0,
            []
        ),


        # 单元素，删除

        (
            [1],
            1,
            0,
            []
        ),


        # 单元素，不删除

        (
            [1],
            2,
            1,
            [1]
        ),


        # 删除全部

        (
            [5,5,5,5],
            5,
            0,
            []
        ),


        # 不删除任何元素

        (
            [1,2,3,4],
            5,
            4,
            [1,2,3,4]
        ),


        # 删除连续元素

        (
            [1,2,2,2,3],
            2,
            2,
            [1,3]
        ),


        # 删除首尾元素

        (
            [2,1,3,2],
            2,
            2,
            [1,3]
        )

    ]



    for nums, val, expected_k, expected_values in test_cases:


        print(
            "\nTesting:",
            "nums =",
            nums,
            "val =",
            val
        )


        test_nums = nums.copy()


        k = remove_element(
            test_nums,
            val
        )


        result = test_nums[:k]


        print(
            "Result:",
            result,
            "k =",
            k
        )


        # 检查返回长度

        assert k == expected_k, (
            f"Wrong k: expected {expected_k}, got {k}"
        )


        # 检查内容（顺序不要求）

        assert sorted(result) == sorted(expected_values), (
            f"Wrong elements: "
            f"expected {expected_values}, got {result}"
        )


        # 前 k 个元素不能包含 val

        assert all(
            x != val
            for x in result
        )



    # =========================
    # 随机测试
    # =========================

    print(
        "\nRandom testing..."
    )


    for _ in range(1000):


        length = random.randint(
            0,
            100
        )


        nums = [

            random.randint(
                0,
                50
            )

            for _ in range(length)

        ]


        val = random.randint(
            0,
            100
        )


        expected = [

            x

            for x in nums

            if x != val

        ]


        test_nums = nums.copy()


        k = remove_element(
            test_nums,
            val
        )


        result = test_nums[:k]


        # 数量正确

        assert k == len(expected)



        # 元素正确（顺序允许改变）

        assert sorted(result) == sorted(expected)



        # 不包含 val

        assert all(
            x != val
            for x in result
        )



    print(
        "\nAll remove element tests passed!"
    )



# =========================
# 执行测试
# =========================

if __name__ == "__main__":

    test_remove_element()