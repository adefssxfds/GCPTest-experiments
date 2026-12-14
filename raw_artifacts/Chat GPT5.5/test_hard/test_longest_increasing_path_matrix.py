class Solution(object):

    def longestIncreasingPath(self, matrix):

        if not matrix or not matrix[0]:
            return 0


        result = 0

        dp = [
            [0 for col in range(len(matrix[0]))]
            for row in range(len(matrix))
        ]


        for row in range(len(matrix)):

            for col in range(len(matrix[0])):

                result = max(
                    result,
                    self.dfs(
                        matrix,
                        dp,
                        row,
                        col
                    )
                )


        return result



    def dfs(self, matrix, dp, i, j):

        if dp[i][j]:
            return dp[i][j]


        max_depth = 0


        direction = [
            [0, 1],
            [0, -1],
            [1, 0],
            [-1, 0]
        ]


        for d in direction:

            x = i + d[0]
            y = j + d[1]


            if (
                0 <= x < len(matrix)
                and
                0 <= y < len(matrix[0])
                and
                matrix[x][y] < matrix[i][j]
            ):

                max_depth = max(
                    max_depth,
                    self.dfs(
                        matrix,
                        dp,
                        x,
                        y
                    )
                )


        dp[i][j] = max_depth + 1


        return dp[i][j]



# ==========================
# 测试代码
# ==========================

def test_longest_increasing_path():


    solution = Solution()


    test_cases = [

        # Example 1
        (
            [
                [9,9,4],
                [6,6,8],
                [2,1,1]
            ],
            4
        ),


        # Example 2
        (
            [
                [3,4,5],
                [3,2,6],
                [2,2,1]
            ],
            4
        ),


        # Example 3
        (
            [
                [1]
            ],
            1
        ),


        # 空矩阵
        (
            [],
            0
        ),


        # 空行
        (
            [[]],
            0
        ),


        # 全部相同
        (
            [
                [7,7],
                [7,7]
            ],
            1
        ),


        # 单行递增
        (
            [
                [1,2,3,4,5]
            ],
            5
        ),


        # 单列递增
        (
            [
                [1],
                [2],
                [3],
                [4]
            ],
            4
        ),


        # 单行递减
        (
            [
                [5,4,3,2,1]
            ],
            5
        ),


        # 复杂递增路径
        (
            [
                [1,2,3],
                [6,5,4],
                [7,8,9]
            ],
            9
        ),


        # 多个局部路径
        (
            [
                [7,8,9],
                [9,7,6],
                [7,2,3]
            ],
            4
        ),


        # 包含负数
        (
            [
                [-3,-2,-1],
                [-6,-5,-4]
            ],
            6
        )
    ]



    for matrix, expected in test_cases:


        result = solution.longestIncreasingPath(
            matrix
        )


        print(
            "Matrix:"
        )

        for row in matrix:
            print(row)


        print(
            f"Output: {result}"
        )

        print(
            f"Expected: {expected}"
        )

        print("------------------------")


        assert result == expected, (

            f"Test failed!\n"
            f"Matrix={matrix}\n"
            f"Expected={expected}\n"
            f"Got={result}"

        )


    print(
        "All longestIncreasingPath tests passed!"
    )



# ==========================
# 运行测试
# ==========================

if __name__ == "__main__":

    test_longest_increasing_path()