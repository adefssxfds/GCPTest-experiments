from typing import List
import random


# =========================
# 被测试函数
# =========================

def remove_duplicates(nums: List[int]) -> int:

    if not nums:

        return 0


    write_index = 1


    for read_index in range(
        1,
        len(nums)
    ):

        if nums[read_index] != nums[read_index-1]:

            nums[write_index] = nums[read_index]

            write_index += 1


    return write_index



def remove_duplicates_alternative(
    nums: List[int]
) -> int:


    if not nums:

        return 0


    unique_count = 1

    last_unique = nums[0]


    for i in range(
        1,
        len(nums)
    ):

        if nums[i] != last_unique:

            nums[unique_count] = nums[i]

            last_unique = nums[i]

            unique_count += 1


    return unique_count



def remove_duplicates_set_approach(
    nums: List[int]
) -> int:


    if not nums:

        return 0


    seen = set()

    write_index = 0


    for read_index in range(
        len(nums)
    ):

        if nums[read_index] not in seen:

            seen.add(nums[read_index])

            nums[write_index] = nums[read_index]

            write_index += 1


    return write_index



def remove_duplicates_optimized(
    nums: List[int]
) -> int:


    if len(nums) <= 1:

        return len(nums)


    j = 0


    for i in range(
        1,
        len(nums)
    ):

        if nums[i] != nums[j]:

            j += 1

            nums[j] = nums[i]


    return j + 1



# =========================
# 测试代码
# =========================

def test_remove_duplicates():


    test_cases = [

        # Example 1

        (
            [1,1,2],
            2,
            [1,2]
        ),


        # Example 2

        (
            [0,0,1,1,1,2,2,3,3,4],
            5,
            [0,1,2,3,4]
        ),


        # 单元素

        (
            [1],
            1,
            [1]
        ),


        # 无重复

        (
            [1,2,3,4,5],
            5,
            [1,2,3,4,5]
        ),


        # 全重复

        (
            [7,7,7,7],
            1,
            [7]
        ),


        # 负数

        (
            [-3,-3,-2,-1,-1],
            3,
            [-3,-2,-1]
        ),


        # 全部相同负数

        (
            [-5,-5,-5],
            1,
            [-5]
        ),


        # 边界重复

        (
            [1,1,1,2,3,3,4,4,4],
            4,
            [1,2,3,4]
        )

    ]



    methods = [

        remove_duplicates,

        remove_duplicates_alternative,

        remove_duplicates_set_approach,

        remove_duplicates_optimized

    ]



    for nums, expected_k, expected_arr in test_cases:


        print(
            "\nTesting:",
            nums
        )


        results = []


        for method in methods:


            test_nums = nums.copy()


            k = method(
                test_nums
            )


            result = test_nums[:k]


            results.append(
                result
            )


            print(
                method.__name__,
                "=> k:",
                k,
                "array:",
                result
            )


            assert k == expected_k, (
                f"{method.__name__} wrong k: "
                f"expected {expected_k}, got {k}"
            )


            assert result == expected_arr, (
                f"{method.__name__} wrong result: "
                f"expected {expected_arr}, got {result}"
            )



        # 四种算法结果一致

        assert all(
            r == results[0]
            for r in results
        )



    # =========================
    # 随机测试
    # =========================

    print(
        "\nRandom testing..."
    )


    for _ in range(1000):


        length = random.randint(
            1,
            100
        )


        # 生成排序数组

        nums = sorted(
            random.randint(
                -100,
                100
            )
            for _ in range(length)
        )


        expected = sorted(
            set(nums)
        )


        expected_k = len(
            expected
        )


        for method in methods:


            test_nums = nums.copy()


            k = method(
                test_nums
            )


            assert k == expected_k


            assert test_nums[:k] == expected



    # =========================
    # 最大规模测试
    # =========================

    print(
        "\nTesting maximum size..."
    )


    nums = sorted(
        random.randint(
            -100,
            100
        )
        for _ in range(30000)
    )


    expected = sorted(
        set(nums)
    )


    for method in methods:


        test_nums = nums.copy()


        k = method(
            test_nums
        )


        assert k == len(expected)

        assert test_nums[:k] == expected



    print(
        "\nAll remove duplicates tests passed!"
    )



# =========================
# 执行测试
# =========================

if __name__ == "__main__":

    test_remove_duplicates()