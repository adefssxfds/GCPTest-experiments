from itertools import permutations
import random


# ======================================
# Solution
# ======================================

class Solution(object):

    def permute(self, nums):

        if len(nums) == 0:

            return []


        if len(nums) == 1:

            return [nums]


        result = []


        for i in range(len(nums)):


            for p in self.permute(
                nums[:i] + nums[i+1:]
            ):

                result.append(
                    [nums[i]] + p
                )


        return result





# ======================================
# 辅助验证函数
# ======================================

def normalize(result):

    """
    排序排列结果
    消除返回顺序影响
    """

    return sorted(
        [
            tuple(x)
            for x in result
        ]
    )





# ======================================
# Example Test
# ======================================

def test_examples():

    solution = Solution()


    tests = [

        (
            [1,2,3],
            [
                [1,2,3],
                [1,3,2],
                [2,1,3],
                [2,3,1],
                [3,1,2],
                [3,2,1]
            ]
        ),


        (
            [0,1],
            [
                [0,1],
                [1,0]
            ]
        ),


        (
            [1],
            [
                [1]
            ]
        )

    ]



    for nums, expected in tests:


        result = solution.permute(
            nums
        )


        assert normalize(result) == normalize(expected), (

            f"Example failed\n"
            f"input={nums}\n"
            f"expected={expected}\n"
            f"got={result}"

        )


    print(
        "Example tests passed!"
    )





# ======================================
# Edge Cases
# ======================================

def test_edge_cases():

    solution = Solution()


    tests = [

        # 一个元素

        (
            [5],
            1
        ),


        # 两个元素

        (
            [1,2],
            2
        ),


        # 负数

        (
            [-1,-2],
            2
        ),


        # 混合数字

        (
            [-1,0,1],
            6
        )

    ]



    for nums, expected_count in tests:


        result = solution.permute(
            nums
        )


        assert len(result) == expected_count, (

            f"Edge failed\n"
            f"input={nums}\n"
            f"expected count={expected_count}\n"
            f"got={len(result)}"

        )


        # 每个排列长度正确

        for p in result:

            assert len(p) == len(nums)


            assert sorted(p) == sorted(nums)



    print(
        "Edge tests passed!"
    )





# ======================================
# Random Test
# 与 itertools.permutations 比较
# ======================================

def random_test():

    solution = Solution()


    print(
        "Running random tests..."
    )


    for _ in range(500):


        n = random.randint(
            1,
            6
        )


        nums = random.sample(
            range(-10,11),
            n
        )


        expected = list(
            permutations(nums)
        )


        result = solution.permute(
            nums
        )


        assert normalize(result) == sorted(expected), (

            f"Random failed\n"
            f"input={nums}\n"
            f"expected={expected}\n"
            f"got={result}"

        )


    print(
        "Random tests passed!"
    )





# ======================================
# Maximum Constraint Test
# n = 6
# ======================================

def performance_test():

    solution = Solution()


    nums = [
        1,2,3,4,5,6
    ]


    result = solution.permute(
        nums
    )


    # 6! = 720

    assert len(result) == 720



    for p in result:

        assert sorted(p) == nums



    print(
        "Performance test passed!"
    )





# ======================================
# Main
# ======================================

if __name__ == "__main__":


    test_examples()


    test_edge_cases()


    random_test()


    performance_test()


    print(
        "\n=========================="
    )

    print(
        "All tests passed successfully!"
    )

    print(
        "=========================="
    )