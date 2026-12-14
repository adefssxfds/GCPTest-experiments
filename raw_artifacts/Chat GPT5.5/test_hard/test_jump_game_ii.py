class Solution(object):

    def jump(self, nums):

        if len(nums) <= 1:
            return 0

        if nums[0] <= 0:
            return 0


        steps = 0
        currentEnd = 0
        farthest = 0


        for i in range(len(nums) - 1):

            farthest = max(
                farthest,
                i + nums[i]
            )


            if i == currentEnd:

                steps += 1
                currentEnd = farthest


                if currentEnd >= len(nums) - 1:
                    break


        return (
            steps
            if farthest >= len(nums) - 1
            else 0
        )



# ==========================
# 测试代码
# ==========================

def test_jump():


    solution = Solution()


    test_cases = [

        # Example 1
        (
            [2, 3, 1, 1, 4],
            2
        ),


        # Example 2
        (
            [2, 3, 0, 1, 4],
            2
        ),


        # 长度为1
        (
            [0],
            0
        ),


        (
            [1],
            0
        ),


        # 一步到达
        (
            [5, 1, 1, 1, 1],
            1
        ),


        # 连续跳跃
        (
            [1, 1, 1, 1, 1],
            4
        ),


        # 大跨度跳跃
        (
            [10, 0, 0, 0, 0],
            1
        ),


        # 需要多次选择最优范围
        (
            [3, 2, 1, 0, 4],
            0
        ),


        # 起点不能移动
        (
            [0, 2, 3],
            0
        ),


        # 复杂情况
        (
            [2, 1, 3, 1, 1, 2, 1],
            3
        ),


        # 大数组测试
        (
            [5,4,3,2,1,0,0,0],
            2
        )
    ]



    for nums, expected in test_cases:


        result = solution.jump(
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

        print("---------------------")


        assert result == expected, (

            f"Test failed!\n"
            f"Input: {nums}\n"
            f"Expected: {expected}\n"
            f"Got: {result}"

        )


    print(
        "All jump tests passed!"
    )



# ==========================
# 运行测试
# ==========================

if __name__ == "__main__":

    test_jump()