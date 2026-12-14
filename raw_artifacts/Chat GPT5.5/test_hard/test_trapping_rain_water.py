# ==========================
# Solution
# ==========================

class Solution(object):

    def trap(self, height):

        if not height:

            return 0



        left = 0

        right = len(height) - 1


        leftMax = 0

        rightMax = 0


        result = 0



        while left < right:


            if height[left] < height[right]:


                if height[left] >= leftMax:

                    leftMax = height[left]

                else:

                    result += leftMax - height[left]


                left += 1



            else:


                if height[right] >= rightMax:

                    rightMax = height[right]

                else:

                    result += rightMax - height[right]


                right -= 1



        return result




# ==========================
# 测试代码
# ==========================

def test_trap():


    solution = Solution()



    test_cases = [


        # Example 1

        {
            "height":
            [
                0,1,0,2,1,0,
                1,3,2,1,2,1
            ],

            "expected":
            6
        },



        # Example 2

        {
            "height":
            [
                4,2,0,3,2,5
            ],

            "expected":
            9
        },



        # 空谷

        {
            "height":
            [
                0,0,0
            ],

            "expected":
            0
        },



        # 单调递增

        {
            "height":
            [
                1,2,3,4,5
            ],

            "expected":
            0
        },



        # 单调递减

        {
            "height":
            [
                5,4,3,2,1
            ],

            "expected":
            0
        },



        # 两边高中间低

        {
            "height":
            [
                5,1,5
            ],

            "expected":
            4
        },



        # 平台

        {
            "height":
            [
                3,3,3,3
            ],

            "expected":
            0
        },



        # 复杂情况

        {
            "height":
            [
                5,2,1,2,1,5
            ],

            "expected":
            14
        },


        # 最小长度

        {
            "height":
            [
                1,0
            ],

            "expected":
            0
        }

    ]



    for case in test_cases:


        height = case["height"]

        expected = case["expected"]



        result = solution.trap(
            height
        )



        print(
            "\nInput:",
            height
        )


        print(
            "Output:",
            result
        )


        print(
            "Expected:",
            expected
        )



        assert result == expected, (

            f"Test failed!\n"
            f"Input:{height}\n"
            f"Expected:{expected}\n"
            f"Got:{result}"
        )



    print(
        "\nAll test cases passed!"
    )




# ==========================
# 运行测试
# ==========================

if __name__ == "__main__":

    test_trap()