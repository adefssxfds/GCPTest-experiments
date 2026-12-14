from typing import Dict


def climb_stairs(n: int) -> int:
    if n <= 2:
        return n
    prev_prev = 1  # f(n-2)
    prev = 2  # f(n-1)
    for i in range(3, n + 1):
        current = prev + prev_prev
        prev_prev = prev
        prev = current

    return prev


def climb_stairs_dp_array(n: int) -> int:
    if n <= 2:
        return n
    dp = [0] * (n + 1)
    dp[1] = 1  # Base case: 1 way to reach step 1
    dp[2] = 2  # Base case: 2 ways to reach step 2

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
        memo[steps] = helper(steps - 1) + helper(steps - 2)
        return memo[steps]

    return helper(n)


def climb_stairs_matrix_exponentiation(n: int) -> int:
    if n <= 2:
        return n

    def matrix_multiply(A, B):
        """Multiply two 2x2 matrices."""
        return [
            [
                A[0][0] * B[0][0] + A[0][1] * B[1][0],
                A[0][0] * B[0][1] + A[0][1] * B[1][1],
            ],
            [
                A[1][0] * B[0][0] + A[1][1] * B[1][0],
                A[1][0] * B[0][1] + A[1][1] * B[1][1],
            ],
        ]

    def matrix_power(matrix, power):
        if power == 1:
            return matrix

        result = [[1, 0], [0, 1]]  # Identity matrix
        base = matrix

        while power > 0:
            if power % 2 == 1:
                result = matrix_multiply(result, base)
            base = matrix_multiply(base, base)
            power //= 2

        return result

    base_matrix = [[1, 1], [1, 0]]
    result_matrix = matrix_power(base_matrix, n - 1)
    return result_matrix[0][0] * 2 + result_matrix[0][1] * 1
