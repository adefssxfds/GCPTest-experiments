class Solution(object):
    def uniquePathsWithObstacles(self, obstacleGrid):

        m, n = len(obstacleGrid), len(obstacleGrid[0])

        dp = [[0 for _ in range(n)] for _ in range(m)]

        if obstacleGrid[0][0] == 1 or obstacleGrid[m-1][n-1] == 1:
            return 0

        dp[0][0] = 1

        # 第一列
        for index in range(1, m):
            if obstacleGrid[index][0] == 1:
                dp[index][0] = 0
            else:
                dp[index][0] = dp[index-1][0]

        # 第一行
        for index in range(1, n):
            if obstacleGrid[0][index] == 1:
                dp[0][index] = 0
            else:
                dp[0][index] = dp[0][index-1]

        # 状态转移
        for index_i in range(1, m):
            for index_j in range(1, n):

                if obstacleGrid[index_i][index_j] == 1:
                    dp[index_i][index_j] = 0
                else:
                    dp[index_i][index_j] = (
                        dp[index_i-1][index_j] +
                        dp[index_i][index_j-1]
                    )

        return dp[m-1][n-1]


# ===========================
# 测试代码
# ===========================

def test_uniquePathsWithObstacles():

    solution = Solution()

    test_cases = [

        {
            "input": [
                [0,0,0],
                [0,1,0],
                [0,0,0]
            ],
            "expected": 2
        },

        {
            "input": [
                [0,1],
                [0,0]
            ],
            "expected": 1
        },

        {
            "input": [
                [1]
            ],
            "expected": 0
        },

        {
            "input": [
                [0]
            ],
            "expected": 1
        },

        {
            "input": [
                [0,1,0],
                [0,0,0],
                [0,0,0]
            ],
            "expected": 2
        },

        {
            "input": [
                [0,0,0],
                [1,1,0],
                [0,0,0]
            ],
            "expected": 1
        },

        {
            "input": [
                [0,0,0,0],
                [0,0,0,0]
            ],
            "expected": 4
        },

        {
            "input": [
                [0],
                [0],
                [0],
                [0]
            ],
            "expected": 1
        },

        {
            "input": [
                [0,0],
                [0,1]
            ],
            "expected": 0
        },

        {
            "input": [
                [0,0,0],
                [0,0,0],
                [0,0,0]
            ],
            "expected": 6
        }
    ]


    passed = 0

    for i, case in enumerate(test_cases):

        result = solution.uniquePathsWithObstacles(case["input"])

        if result == case["expected"]:
            print(f"Test {i + 1}: Passed ✅")
            passed += 1

        else:
            print(f"Test {i + 1}: Failed ❌")
            print("Input:")
            for row in case["input"]:
                print(row)
            print("Output:", result)
            print("Expected:", case["expected"])


    print("\n======================")
    print(f"Passed {passed}/{len(test_cases)} tests")
    print("======================")


# 执行测试
test_uniquePathsWithObstacles()