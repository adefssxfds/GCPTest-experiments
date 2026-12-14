import random


# ================================
# Solution
# ================================

class Solution(object):

    def maxSubArray(self, nums):

        if not nums:
            return 0


        currSum, result = nums[0], nums[0]


        for index in range(1, len(nums)):

            currSum = max(
                nums[index],
                currSum + nums[index]
            )

            result = max(
                result,
                currSum
            )


        return result



# ================================
# 暴力验证函数
# 用于随机测试
# ================================

def brute_force(nums):

    max_sum = nums[0]


    for i in range(len(nums)):

        current = 0


        for j in range(i, len(nums)):

            current += nums[j]

            max_sum = max(
                max_sum,
                current
            )


    return max_sum



# ================================
# 官方示例测试
# ================================

def test_examples():

    solution = Solution()


    test_cases = [

        (
            [-2,1,-3,4,-1,2,1,-5,4],
            6
        ),

        (
            [1],
            1
        ),

        (
            [5,4,-1,7,8],
            23
        )

    ]


    for nums, expected in test_cases:


        result = solution.maxSubArray(nums)


        assert result == expected, (
            f"Failed\n"
            f"Input: {nums}\n"
            f"Expected: {expected}\n"
            f"Got: {result}"
        )


    print("Example tests passed!")



# ================================
# 边界测试
# ================================

def test_edge_cases():

    solution = Solution()


    cases = [

        # 全负数
        (
            [-5,-2,-8,-1],
            -1
        ),


        # 两个元素
        (
            [-1,2],
            2
        ),


        (
            [-2,-1],
            -1
        ),


        # 只有正数
        (
            [1,2,3,4],
            10
        ),


        # 正负交替
        (
            [1,-1,1,-1,1],
            1
        ),


        # 大负数中间
        (
            [10,-100,20,30],
            50
        ),


        # 单个负数
        (
            [-10],
            -10
        )

    ]


    for nums, expected in cases:


        result = solution.maxSubArray(nums)


        assert result == expected, (
            f"Edge failed\n"
            f"{nums}\n"
            f"expected={expected}, got={result}"
        )


    print("Edge tests passed!")



# ================================
# 随机测试
# 与暴力算法比较
# ================================

def random_test():

    solution = Solution()


    print("Running random tests...")


    for _ in range(1000):


        length = random.randint(1,30)


        nums = [
            random.randint(-20,20)
            for _ in range(length)
        ]


        expected = brute_force(nums)


        result = solution.maxSubArray(nums)



        assert result == expected, (

            "Random test failed\n"
            f"nums={nums}\n"
            f"expected={expected}\n"
            f"got={result}"

        )


    print("Random tests passed!")



# ================================
# 最大数据规模测试
# nums.length <= 100000
# ================================

def performance_test():

    solution = Solution()


    print("Running performance test...")


    nums = [
        random.randint(-10000,10000)
        for _ in range(100000)
    ]


    result = solution.maxSubArray(nums)


    assert isinstance(result, int)


    print(
        "Performance test passed!"
    )



# ================================
# Main
# ================================

if __name__ == "__main__":


    test_examples()


    test_edge_cases()


    random_test()


    performance_test()


    print(
        "\n=============================="
    )

    print(
        "All tests passed successfully!"
    )

    print(
        "=============================="
    )