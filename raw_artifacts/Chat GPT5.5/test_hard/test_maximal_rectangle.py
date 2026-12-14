class Solution(object):

    def largestRectangleArea(self, heights):

        if not heights:
            return 0


        stack = []
        result = 0
        index = 0


        while index < len(heights):

            if not stack or heights[index] >= heights[stack[-1]]:

                stack.append(index)
                index += 1

            else:

                curr = stack.pop()


                if not stack:

                    area = heights[curr] * index

                else:

                    area = heights[curr] * (
                        index - stack[-1] - 1
                    )


                result = max(
                    result,
                    area
                )


        while stack:

            curr = stack.pop()


            if not stack:

                area = heights[curr] * index

            else:

                area = heights[curr] * (
                    index - stack[-1] - 1
                )


            result = max(
                result,
                area
            )


        return result



    def maximalRectangle(self, matrix):

        if not matrix:

            return 0


        m = len(matrix)
        n = len(matrix[0])


        heights = [
            0 for _ in range(n)
        ]


        result = 0


        for i in range(m):

            for j in range(n):

                if matrix[i][j] != '0':

                    heights[j] += 1

                else:

                    heights[j] = 0



            result = max(
                result,
                self.largestRectangleArea(
                    heights
                )
            )


        return result




# ==========================
# 测试代码
# ==========================

def test_maximal_rectangle():


    solution = Solution()


    test_cases = [

        # Example 1
        (
            [
                "10100",
                "10111",
                "11111",
                "10010"
            ],
            6
        ),


        # 全0矩阵
        (
            [
                "000",
                "000"
            ],
            0
        ),


        # 全1矩阵
        (
            [
                "111",
                "111",
                "111"
            ],
            9
        ),


        # 单行
        (
            [
                "11111"
            ],
            5
        ),


        (
            [
                "10101"
            ],
            1
        ),


        # 单列
        (
            [
                "1",
                "1",
                "1",
                "1"
            ],
            4
        ),


        (
            [
                "1",
                "0",
                "1"
            ],
            1
        ),


        # 复杂矩形
        (
            [
                "1101",
                "1101",
                "1111"
            ],
            6
        ),


        # 多个区域
        (
            [
                "1011",
                "1111",
                "1110"
            ],
            6
        ),


        # 空矩阵
        (
            [],
            0
        ),


        # 最大矩形在中间
        (
            [
                "0110",
                "1111",
                "1111",
                "0110"
            ],
            8
        ),


        # 不规则情况
        (
            [
                "10",
                "11",
                "11"
            ],
            4
        )
    ]



    for matrix, expected in test_cases:


        result = solution.maximalRectangle(
            matrix
        )


        print(
            "Matrix:"
        )

        for row in matrix:
            print(row)


        print(
            f"Output   : {result}"
        )

        print(
            f"Expected : {expected}"
        )

        print("------------------------")


        assert result == expected, (

            f"Test failed!\n"
            f"Matrix={matrix}\n"
            f"Expected={expected}\n"
            f"Got={result}"

        )


    print(
        "All maximalRectangle tests passed!"
    )



# ==========================
# 运行测试
# ==========================

if __name__ == "__main__":

    test_maximal_rectangle()