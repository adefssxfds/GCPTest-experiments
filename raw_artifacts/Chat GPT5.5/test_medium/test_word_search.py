class Solution(object):
    def exist(self, board, word):

        for row in range(len(board)):
            for col in range(len(board[0])):
                if self.dfs(board, word, row, col, 0):
                    return True
        return False

    def dfs(self, board, word, row, col, curr_len):

        # 越界判断
        if row < 0 or col < 0 or row >= len(board) or col >= len(board[0]):
            return False

        # 当前字符不匹配
        if board[row][col] != word[curr_len]:
            return False

        # 标记访问
        c = board[row][col]
        board[row][col] = '#'

        # 找到完整单词
        if curr_len == len(word) - 1:
            board[row][col] = c
            return True

        # 四个方向搜索
        found = (
            self.dfs(board, word, row - 1, col, curr_len + 1) or
            self.dfs(board, word, row + 1, col, curr_len + 1) or
            self.dfs(board, word, row, col - 1, curr_len + 1) or
            self.dfs(board, word, row, col + 1, curr_len + 1)
        )

        # 恢复现场
        board[row][col] = c

        return found


# ==========================
# 测试代码
# ==========================

def run_test(board, word, expected):
    solution = Solution()

    # 防止修改原始测试数据
    test_board = [row[:] for row in board]

    result = solution.exist(test_board, word)

    print("Board:")
    for row in board:
        print(row)

    print("Word:", word)
    print("Expected:", expected)
    print("Output:", result)

    if result == expected:
        print("✅ Test Passed")
    else:
        print("❌ Test Failed")

    print("-" * 50)


# 测试案例

tests = [
    (
        [
            ["A","B","C","E"],
            ["S","F","C","S"],
            ["A","D","E","E"]
        ],
        "ABCCED",
        True
    ),

    (
        [
            ["A","B","C","E"],
            ["S","F","C","S"],
            ["A","D","E","E"]
        ],
        "SEE",
        True
    ),

    (
        [
            ["A","B","C","E"],
            ["S","F","C","S"],
            ["A","D","E","E"]
        ],
        "ABCB",
        False
    ),

    # 单字符测试
    (
        [
            ["A"]
        ],
        "A",
        True
    ),

    # 不存在字符
    (
        [
            ["A","B"],
            ["C","D"]
        ],
        "ABF",
        False
    ),

    # 需要回溯测试
    (
        [
            ["A","B","C"],
            ["D","E","F"],
            ["G","H","I"]
        ],
        "ABEHI",
        True
    ),

    # 不能重复使用同一个格子
    (
        [
            ["A","A"]
        ],
        "AAA",
        False
    )
]


# 执行所有测试
for board, word, expected in tests:
    run_test(board, word, expected)