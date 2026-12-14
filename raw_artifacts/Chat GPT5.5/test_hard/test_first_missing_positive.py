class Solution(object):

    def firstMissingPositive(self, nums):

        index_i = 0

        # 将非正数移动到数组前面
        for index_j in range(len(nums)):

            if nums[index_j] <= 0:

                nums[index_i], nums[index_j] = (
                    nums[index_j],
                    nums[index_i]
                )

                index_i += 1


        # 标记出现过的正数
        for index in range(index_i, len(nums)):

            value = abs(nums[index])

            if (
                value - 1 < len(nums)
                and nums[value - 1] > 0
            ):

                nums[value - 1] = -nums[value - 1]


        # 找第一个没有标记的位置
        for index in range(len(nums)):

            if nums[index] > 0:

                return index + 1


        return len(nums) + 1



# ==========================
# 测试代码
# ==========================

def test_first_missing_positive():

    solution = Solution()


    test_cases = [

        # Example 1
        (
            [1, 2, 0],
            3
        ),


        # Example 2
        (
            [3, 4, -1, 1],
            2
        ),


        # Example 3
        (
            [7, 8, 9, 11, 12],
            1
        ),


        # 空数组
        (
            [],
            1
        ),


        # 单元素
        (
            [1],
            2
        ),


        (
            [2],
            1
        ),


        # 全负数
        (
            [-1, -2, -3],
            1
        ),


        # 连续正整数
        (
            [1, 2, 3, 4, 5],
            6
        ),


        # 缺少中间数字
        (
            [1, 2, 4, 5],
            3
        ),


        # 重复数字
        (
            [1, 1, 2, 2],
            3
        ),


        # 含0和负数
        (
            [0, -1, 2, 1],
            3
        ),


        # 大量无关数字
        (
            [100, 200, -5, 3, 2],
            1
        ),


        # 最大连续范围
        (
            [1, 2, 3, 4, 5, 6, 7, 9],
            8
        )
    ]



    for nums, expected in test_cases:


        # 因为算法会修改数组
        test_nums = nums.copy()


        result = solution.firstMissingPositive(
            test_nums
        )


        print(
            f"Input: {nums}"
        )

        print(
            f"Output: {result}"
        )

        print(
            f"Expected: {expected}"
        )

        print("---------------------")


        assert result == expected, (

            f"Test failed!\n"
            f"Input: {nums}\n"
            f"Expected: {expected}\n"
            f"Got: {result}"

        )


    print(
        "All firstMissingPositive tests passed!"
    )



# ==========================
# 运行测试
# ==========================

if __name__ == "__main__":

    test_first_missing_positive()