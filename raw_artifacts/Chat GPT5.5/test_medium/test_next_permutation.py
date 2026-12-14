import random
from itertools import permutations



# =====================================
# Solution
# =====================================

class Solution(object):

    def nextPermutation(self, nums):

        index_i = len(nums) - 2


        while (
            index_i >= 0
            and nums[index_i] >= nums[index_i + 1]
        ):
            index_i -= 1



        if index_i >= 0:

            index_j = len(nums) - 1


            while (
                index_j >= index_i
                and nums[index_j] <= nums[index_i]
            ):
                index_j -= 1



            nums[index_i], nums[index_j] = (
                nums[index_j],
                nums[index_i]
            )



        start = index_i + 1

        end = len(nums) - 1



        while start < end:

            nums[start], nums[end] = (
                nums[end],
                nums[start]
            )

            start += 1

            end -= 1





# =====================================
# Example Test
# =====================================

def test_examples():

    solution = Solution()


    tests = [

        (
            [1,2,3],
            [1,3,2]
        ),

        (
            [3,2,1],
            [1,2,3]
        ),

        (
            [1,1,5],
            [1,5,1]
        )

    ]


    for nums, expected in tests:


        solution.nextPermutation(nums)


        assert nums == expected, (

            f"Example failed\n"
            f"expected={expected}\n"
            f"got={nums}"

        )


    print("Example tests passed!")





# =====================================
# Edge Case Test
# =====================================

def test_edge_cases():

    solution = Solution()


    tests = [

        # 长度1

        (
            [1],
            [1]
        ),


        # 长度2

        (
            [1,2],
            [2,1]
        ),


        (
            [2,1],
            [1,2]
        ),


        # 重复数字

        (
            [1,5,1],
            [5,1,1]
        ),


        (
            [2,2,1],
            [1,2,2]
        ),


        # 已经递减

        (
            [5,4,3,2,1],
            [1,2,3,4,5]
        ),


        # 多个重复

        (
            [1,1,2,2],
            [1,2,1,2]
        )

    ]



    for nums, expected in tests:


        solution.nextPermutation(nums)


        assert nums == expected, (

            f"Edge failed\n"
            f"expected={expected}\n"
            f"got={nums}"

        )


    print("Edge tests passed!")





# =====================================
# 暴力生成验证
# =====================================

def brute_force_next(nums):


    all_perm = sorted(
        set(permutations(nums))
    )


    current = tuple(nums)


    index = all_perm.index(
        current
    )


    if index == len(all_perm)-1:

        return list(
            all_perm[0]
        )


    return list(
        all_perm[index+1]
    )





# =====================================
# Random Test
# =====================================

def random_test():

    solution = Solution()


    print(
        "Running random tests..."
    )


    for _ in range(1000):


        length = random.randint(
            1,
            7
        )


        nums = [

            random.randint(0,5)

            for _ in range(length)

        ]


        expected = brute_force_next(
            nums
        )


        test_nums = nums.copy()


        solution.nextPermutation(
            test_nums
        )


        assert test_nums == expected, (

            f"Random failed\n"
            f"input={nums}\n"
            f"expected={expected}\n"
            f"got={test_nums}"

        )


    print(
        "Random tests passed!"
    )





# =====================================
# Sequential Test
# 验证连续nextPermutation
# =====================================

def sequential_test():

    solution = Solution()


    nums = [
        1,2,3
    ]


    results = []


    for _ in range(6):

        results.append(
            nums.copy()
        )

        solution.nextPermutation(
            nums
        )



    expected = [

        [1,2,3],

        [1,3,2],

        [2,1,3],

        [2,3,1],

        [3,1,2],

        [3,2,1]

    ]



    assert results == expected


    print(
        "Sequential test passed!"
    )





# =====================================
# Main
# =====================================

if __name__ == "__main__":


    test_examples()


    test_edge_cases()


    random_test()


    sequential_test()


    print(
        "\n=========================="
    )

    print(
        "All tests passed successfully!"
    )

    print(
        "=========================="
    )