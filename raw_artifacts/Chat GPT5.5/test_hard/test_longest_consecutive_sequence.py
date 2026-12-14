class Solution(object):

    def longestConsecutive(self, nums):

        result = 0

        nums = set(nums)


        for num in nums:

            # 判断是否是连续序列起点
            if num - 1 not in nums:

                curr = num
                length = 1


                while curr + 1 in nums:

                    curr += 1
                    length += 1


                result = max(
                    result,
                    length
                )


        return result



# ==========================
# 测试代码
# ==========================

def test_longest_consecutive():


    solution = Solution()


    test_cases = [

        # Example 1
        (
            [100, 4, 200, 1, 3, 2],
            4
        ),


        # Example 2
        (
            [0,3,7,2,5,8,4,6,0,1],
            9
        ),


        # Example 3
        (
            [1,0,1,2],
            3
        ),


        # 空数组
        (
            [],
            0
        ),


        # 单元素
        (
            [10],
            1
        ),


        # 无连续元素
        (
            [10,30,50],
            1
        ),


        # 全部重复
        (
            [5,5,5,5],
            1
        ),


        # 完全连续
        (
            [1,2,3,4,5,6],
            6
        ),


        # 负数连续
        (
            [-5,-4,-3,-2,-1],
            5
        ),


        # 正负混合
        (
            [-2,-1,0,1,3,4],
            4
        ),


        # 存在多个连续区间
        (
            [1,2,3,10,11,12,13],
            4
        ),


        # 大范围数字
        (
            [1000000000,999999999,999999998],
            3
        ),


        # 乱序复杂情况
        (
            [9,1,4,7,3,-1,0,5,8,-1,6],
            7
        )
    ]



    for nums, expected in test_cases:


        result = solution.longestConsecutive(
            nums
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

        print("------------------------")


        assert result == expected, (

            f"Test failed!\n"
            f"Input: {nums}\n"
            f"Expected: {expected}\n"
            f"Got: {result}"

        )


    print(
        "All longestConsecutive tests passed!"
    )



# ==========================
# 运行测试
# ==========================

if __name__ == "__main__":

    test_longest_consecutive()