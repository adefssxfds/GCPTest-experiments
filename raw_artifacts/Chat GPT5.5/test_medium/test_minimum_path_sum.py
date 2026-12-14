from typing import List
import random


# =====================================
# Solution
# =====================================

class Solution(object):

    def minPathSum(self, grid):

        if not grid:
            return 0


        row, col = len(grid), len(grid[0])


        dp = [
            [0 for _ in range(col)]
            for _ in range(row)
        ]


        dp[0][0] = grid[0][0]


        # 第一列初始化
        for i in range(1, row):

            dp[i][0] = (
                dp[i-1][0]
                +
                grid[i][0]
            )


        # 第一行初始化
        for j in range(1, col):

            dp[0][j] = (
                dp[0][j-1]
                +
                grid[0][j]
            )


        # 状态转移

        for i in range(1, row):

            for j in range(1, col):

                dp[i][j] = (

                    min(
                        dp[i-1][j],
                        dp[i][j-1]
                    )
                    +
                    grid[i][j]

                )


        return dp[row-1][col-1]





# =====================================
# 暴力 DFS
# 用于随机验证
# =====================================

def brute_force(grid):

    row = len(grid)

    col = len(grid[0])


    def dfs(i,j):

        if i == row-1 and j == col-1:

            return grid[i][j]


        ans = float("inf")


        # down
        if i + 1 < row:

            ans = min(
                ans,
                dfs(i+1,j)
            )


        # right
        if j + 1 < col:

            ans = min(
                ans,
                dfs(i,j+1)
            )


        return ans + grid[i][j]


    return dfs(0,0)





# =====================================
# Example Test
# =====================================

def test_examples():

    solution = Solution()


    tests = [

        (
            [
                [1,3,1],
                [1,5,1],
                [4,2,1]
            ],
            7
        ),


        (
            [
                [1,2,3],
                [4,5,6]
            ],
            12
        )

    ]



    for grid, expected in tests:


        result = solution.minPathSum(grid)


        assert result == expected, (

            f"Example failed\n"
            f"grid={grid}\n"
            f"expected={expected}\n"
            f"got={result}"

        )


    print("Example tests passed!")





# =====================================
# Edge Case Test
# =====================================

def test_edge_cases():

    solution = Solution()


    tests = [

        # 空数组

        (
            [],
            0
        ),


        # 单元素

        (
            [[5]],
            5
        ),


        (
            [[0]],
            0
        ),


        # 单行

        (
            [[1,2,3,4]],
            10
        ),


        # 单列

        (
            [
                [1],
                [2],
                [3],
                [4]
            ],
            10
        ),


        # 全0

        (
            [
                [0,0],
                [0,0]
            ],
            0
        ),


        # 最大元素

        (
            [
                [200,200],
                [200,200]
            ],
            600
        ),


        # 需要选择正确路径

        (
            [
                [1,9,9],
                [1,1,9],
                [9,1,1]
            ],
            5
        )

    ]



    for grid, expected in tests:


        result = solution.minPathSum(grid)


        assert result == expected, (

            f"Edge failed\n"
            f"grid={grid}\n"
            f"expected={expected}\n"
            f"got={result}"

        )


    print("Edge tests passed!")





# =====================================
# Random Test
# 与暴力 DFS 比较
# =====================================

def random_test():

    solution = Solution()


    print(
        "Running random tests..."
    )


    for _ in range(500):


        row = random.randint(
            1,
            5
        )


        col = random.randint(
            1,
            5
        )


        grid = [

            [
                random.randint(0,20)
                for _ in range(col)
            ]

            for _ in range(row)

        ]



        expected = brute_force(
            grid
        )


        result = solution.minPathSum(
            grid
        )



        assert result == expected, (

            f"Random failed\n"
            f"grid={grid}\n"
            f"expected={expected}\n"
            f"got={result}"

        )


    print(
        "Random tests passed!"
    )





# =====================================
# Performance Test
# 最大限制 200*200
# =====================================

def performance_test():

    solution = Solution()


    print(
        "Running performance test..."
    )


    grid = [

        [
            random.randint(0,200)
            for _ in range(200)
        ]

        for _ in range(200)

    ]


    result = solution.minPathSum(
        grid
    )


    assert isinstance(
        result,
        int
    )


    print(
        "Performance test passed!"
    )





# =====================================
# Main
# =====================================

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