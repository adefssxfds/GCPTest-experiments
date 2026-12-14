from typing import Dict


# =========================
# 被测试函数
# =========================

def climb_stairs(n: int) -> int:
    if n <= 2:
        return n

    prev_prev = 1
    prev = 2

    for i in range(3, n + 1):
        current = prev + prev_prev
        prev_prev = prev
        prev = current

    return prev


def climb_stairs_dp_array(n: int) -> int:
    if n <= 2:
        return n

    dp = [0] * (n + 1)
    dp[1] = 1
    dp[2] = 2

    for i in range(3, n + 1):
        dp[i] = dp[i - 1] + dp[i - 2]

    return dp[n]


def climb_stairs_memoization(n: int) -> int:
    memo: Dict[int, int] = {}

    def helper(steps: int) -> int:
        if steps <= 2:
            return steps

        if steps in memo:
            return memo[steps]

        memo[steps] = (
            helper(steps - 1)
            + helper(steps - 2)
        )

        return memo[steps]

    return helper(n)


def climb_stairs_matrix_exponentiation(n: int) -> int:

    if n <= 2:
        return n

    def matrix_multiply(A, B):
        return [
            [
                A[0][0] * B[0][0] + A[0][1] * B[1][0],
                A[0][0] * B[0][1] + A[0][1] * B[1][1]
            ],
            [
                A[1][0] * B[0][0] + A[1][1] * B[1][0],
                A[1][0] * B[0][1] + A[1][1] * B[1][1]
            ]
        ]

    def matrix_power(matrix, power):

        result = [
            [1, 0],
            [0, 1]
        ]

        base = matrix

        while power > 0:

            if power % 2 == 1:
                result = matrix_multiply(
                    result,
                    base
                )

            base = matrix_multiply(
                base,
                base
            )

            power //= 2

        return result


    base_matrix = [
        [1, 1],
        [1, 0]
    ]

    result_matrix = matrix_power(
        base_matrix,
        n - 1
    )

    return (
        result_matrix[0][0] * 2
        + result_matrix[0][1]
    )


# =========================
# 测试代码
# =========================

def test_climb_stairs():

    # 测试数据
    test_cases = [
        # LeetCode 示例
        (2, 2),
        (3, 3),

        # 边界情况
        (1, 1),

        # 普通情况
        (4, 5),
        (5, 8),
        (6, 13),
        (10, 89),

        # 最大约束
        (45, 1836311903)
    ]


    # 所有待测试方法
    methods = [
        climb_stairs,
        climb_stairs_dp_array,
        climb_stairs_memoization,
        climb_stairs_matrix_exponentiation
    ]


    for n, expected in test_cases:

        print(f"\nTesting n = {n}")

        results = []

        for method in methods:

            result = method(n)

            results.append(result)

            print(
                f"{method.__name__}: {result}"
            )


            # 检查单个结果
            assert result == expected, (
                f"{method.__name__} failed: "
                f"expected {expected}, got {result}"
            )


        # 检查所有算法结果一致
        assert len(set(results)) == 1, (
            "Different implementations "
            "returned different results"
        )


    print(
        "\nAll climb stairs tests passed!"
    )


# =========================
# 执行测试
# =========================

if __name__ == "__main__":
    test_climb_stairs()