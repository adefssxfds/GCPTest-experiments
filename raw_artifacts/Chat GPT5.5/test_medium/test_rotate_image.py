class Solution(object):
    def rotate(self, matrix):
        n = len(matrix)

        if n % 2 == 0:
            m = n // 2
        else:
            m = n // 2 + 1

        for i in range(n // 2):
            for j in range(m):
                temp = matrix[i][j]

                matrix[i][j] = matrix[n-j-1][i]

                matrix[n-j-1][i] = matrix[n-i-1][n-j-1]

                matrix[n-i-1][n-j-1] = matrix[j][n-i-1]

                matrix[j][n-i-1] = temp


# ======================
# 测试代码
# ======================

def test_rotate(input_matrix, expected):
    solution = Solution()

    # 保存原矩阵副本，验证是否原地修改
    matrix = [row[:] for row in input_matrix]

    # 记录地址
    old_id = id(matrix)

    solution.rotate(matrix)

    # 验证结果
    assert matrix == expected, \
        f"测试失败\n输入: {input_matrix}\n输出: {matrix}\n期望: {expected}"

    # 验证原地修改
    assert id(matrix) == old_id, \
        "没有进行原地修改"

    print("测试通过:", input_matrix)


# ======================
# 测试案例
# ======================

# Case 1: 3x3 奇数矩阵
test_rotate(
    [
        [1,2,3],
        [4,5,6],
        [7,8,9]
    ],
    [
        [7,4,1],
        [8,5,2],
        [9,6,3]
    ]
)


# Case 2: 4x4 偶数矩阵
test_rotate(
    [
        [5,1,9,11],
        [2,4,8,10],
        [13,3,6,7],
        [15,14,12,16]
    ],
    [
        [15,13,2,5],
        [14,3,4,1],
        [12,6,8,9],
        [16,7,10,11]
    ]
)


# Case 3: 1x1矩阵
test_rotate(
    [
        [10]
    ],
    [
        [10]
    ]
)


# Case 4: 2x2矩阵
test_rotate(
    [
        [1,2],
        [3,4]
    ],
    [
        [3,1],
        [4,2]
    ]
)


# Case 5: 含负数
test_rotate(
    [
        [-1,-2],
        [-3,-4]
    ],
    [
        [-3,-1],
        [-4,-2]
    ]
)


# Case 6: 较大矩阵
test_rotate(
    [
        [1,2,3,4,5],
        [6,7,8,9,10],
        [11,12,13,14,15],
        [16,17,18,19,20],
        [21,22,23,24,25]
    ],
    [
        [21,16,11,6,1],
        [22,17,12,7,2],
        [23,18,13,8,3],
        [24,19,14,9,4],
        [25,20,15,10,5]
    ]
)


print("\n全部测试通过！")