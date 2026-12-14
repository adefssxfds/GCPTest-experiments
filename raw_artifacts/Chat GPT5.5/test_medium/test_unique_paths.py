class Solution(object):
    def uniquePaths(self, m, n):

        dp = [[0 for _ in range(n)] for _ in range(m)]

        # 第一列初始化
        for index in range(m):
            dp[index][0] = 1

        # 第一行初始化
        for index in range(n):
            dp[0][index] = 1

        # 状态转移
        for index_i in range(1, m):
            for index_j in range(1, n):
                dp[index_i][index_j] = (
                    dp[index_i-1][index_j] +
                    dp[index_i][index_j-1]
                )

        return dp[m-1][n-1]


# ==========================
# 测试代码
# ==========================

def test_uniquePaths():

    solution = Solution()

    test_cases = [
        {
            "m": 3,
            "n": 7,
            "expected": 28
        },

        {
            "m": 3,
            "n": 2,
            "expected": 3
        },

        {
            "m": 1,
            "n": 1,
            "expected": 1
        },

        {
            "m": 1,
            "n": 5,
            "expected": 1
        },

        {
            "m": 5,
            "n": 1,
            "expected": 1
        },

        {
            "m": 2,
            "n": 2,
            "expected": 2
        },

        {
            "m": 3,
            "n": 3,
            "expected": 6
        },

        {
            "m": 4,
            "n": 4,
            "expected": 20
        },

        {
            "m": 7,
            "n": 3,
            "expected": 28
        },

        {
            "m": 10,
            "n": 10,
            "expected": 48620
        }
    ]


    passed = 0

    for i, case in enumerate(test_cases):

        result = solution.uniquePaths(
            case["m"],
            case["n"]
        )

        if result == case["expected"]:
            print(f"Test {i + 1}: Passed ✅")
            passed += 1

        else:
            print(f"Test {i + 1}: Failed ❌")
            print("Input:")
            print("m =", case["m"], "n =", case["n"])
            print("Output:", result)
            print("Expected:", case["expected"])


    print("\n======================")
    print(f"Passed {passed}/{len(test_cases)} tests")
    print("======================")


# 执行测试
test_uniquePaths()