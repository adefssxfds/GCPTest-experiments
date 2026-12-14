from typing import List
import random
from collections import Counter


# =========================
# 被测试函数
# =========================

def single_number(nums: List[int]) -> int:

    result = 0

    for num in nums:

        result ^= num

    return result



def single_number_hash_set(nums: List[int]) -> int:

    seen = set()

    for num in nums:

        if num in seen:

            seen.remove(num)

        else:

            seen.add(num)


    return seen.pop()



def single_number_counter(nums: List[int]) -> int:

    count = Counter(nums)


    for num, freq in count.items():

        if freq == 1:

            return num


    raise ValueError(
        "No single number found"
    )



def single_number_sum_trick(nums: List[int]) -> int:

    unique_nums = set(nums)


    return (
        2 * sum(unique_nums)
        -
        sum(nums)
    )



def single_number_sorting(nums: List[int]) -> int:

    nums.sort()


    for i in range(
        0,
        len(nums) - 1,
        2
    ):

        if nums[i] != nums[i + 1]:

            return nums[i]


    return nums[-1]



# =========================
# 测试数据生成
# =========================

def generate_test_case(size):


    single = random.randint(
        -30000,
        30000
    )


    values = set()


    while len(values) < size:

        num = random.randint(
            -30000,
            30000
        )

        if num != single:

            values.add(num)



    nums = [single]


    for num in values:

        nums.extend(
            [
                num,
                num
            ]
        )


    random.shuffle(
        nums
    )


    return nums, single



# =========================
# 测试
# =========================

def test_single_number():


    test_cases = [

        # Example 1

        (
            [2,2,1],
            1
        ),


        # Example 2

        (
            [4,1,2,1,2],
            4
        ),


        # Example 3

        (
            [1],
            1
        ),


        # 负数

        (
            [-1,-1,-2],
            -2
        ),


        # 大数字

        (
            [30000,30000,-30000],
            -30000
        ),


        # 单个负数

        (
            [-5],
            -5
        )

    ]



    methods = [

        single_number,

        single_number_hash_set,

        single_number_counter,

        single_number_sum_trick,

        single_number_sorting

    ]



    for nums, expected in test_cases:


        print(
            "\nTesting:",
            nums
        )


        results = []


        for method in methods:


            test_nums = nums.copy()


            result = method(
                test_nums
            )


            print(
                method.__name__,
                "=>",
                result
            )


            results.append(
                result
            )


            assert result == expected, (
                f"{method.__name__} failed"
            )



        assert all(
            x == results[0]
            for x in results
        )



    # =========================
    # 随机测试
    # =========================

    print(
        "\nRandom testing..."
    )


    for _ in range(5000):


        size = random.randint(
            1,
            100
        )


        nums, expected = generate_test_case(
            size
        )


        results = []


        for method in methods:


            test_nums = nums.copy()


            result = method(
                test_nums
            )


            results.append(
                result
            )


            assert result == expected



        assert all(
            x == results[0]
            for x in results
        )



    # =========================
    # 最大规模测试
    # =========================

    print(
        "\nLarge input testing..."
    )


    nums = []


    single = 12345


    for i in range(
        15000
    ):

        nums.extend(
            [
                i,
                i
            ]
        )


    nums.append(
        single
    )


    random.shuffle(
        nums
    )


    assert single_number(
        nums
    ) == single



    print(
        "\nAll single number tests passed!"
    )



# =========================
# 执行测试
# =========================

if __name__ == "__main__":

    test_single_number()