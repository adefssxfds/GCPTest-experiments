class Solution(object):
    def exist(self, board, word):
        result = False
        for row in range(len(board)):
            for col in range(len(board[0])):
                if self.dfs(board, word, row, col, 0):
                    return True
        return False

    def dfs(self, board, word, row, col, curr_len):
        if row < 0 or col < 0 or row >= len(board) or col >= len(board[0]):
            return False
        if board[row][col] == word[curr_len]:
            c = board[row][col]
            board[row][col] = "#"

            if curr_len == len(word) - 1:
                return True
            elif (
                self.dfs(board, word, row - 1, col, curr_len + 1)
                or self.dfs(board, word, row + 1, col, curr_len + 1)
                or self.dfs(board, word, row, col - 1, curr_len + 1)
                or self.dfs(board, word, row, col + 1, curr_len + 1)
            ):
                return True

            board[row][col] = c
        return False


# 测试代码
def test_word_search():
    solution = Solution()

    # 测试用例1: 预期 True
    board1 = [["A", "B", "C", "E"], ["S", "F", "C", "S"], ["A", "D", "E", "E"]]
    word1 = "ABCCED"
    result1 = solution.exist(board1, word1)
    print(
        f"测试1 - board={[['A', 'B', 'C', 'E'], ['S', 'F', 'C', 'S'], ['A', 'D', 'E', 'E']]}, word='ABCCED'"
    )
    print(f"结果: {result1} (预期: True)")
    print()

    # 测试用例2: 预期 True
    board2 = [["A", "B", "C", "E"], ["S", "F", "C", "S"], ["A", "D", "E", "E"]]
    word2 = "SEE"
    result2 = solution.exist(board2, word2)
    print(
        f"测试2 - board={[['A', 'B', 'C', 'E'], ['S', 'F', 'C', 'S'], ['A', 'D', 'E', 'E']]}, word='SEE'"
    )
    print(f"结果: {result2} (预期: True)")
    print()

    # 测试用例3: 预期 False
    board3 = [["A", "B", "C", "E"], ["S", "F", "C", "S"], ["A", "D", "E", "E"]]
    word3 = "ABCB"
    result3 = solution.exist(board3, word3)
    print(
        f"测试3 - board={[['A', 'B', 'C', 'E'], ['S', 'F', 'C', 'S'], ['A', 'D', 'E', 'E']]}, word='ABCB'"
    )
    print(f"结果: {result3} (预期: False)")
    print()

    # 额外测试用例4: 单个字符
    board4 = [["A"]]
    word4 = "A"
    result4 = solution.exist(board4, word4)
    print(f"测试4 - board={[['A']]}, word='A'")
    print(f"结果: {result4} (预期: True)")
    print()

    # 额外测试用例5: 单个字符不匹配
    board5 = [["B"]]
    word5 = "A"
    result5 = solution.exist(board5, word5)
    print(f"测试5 - board={[['B']]}, word='A'")
    print(f"结果: {result5} (预期: False)")
    print()

    # 额外测试用例6: 2x2网格
    board6 = [["A", "B"], ["C", "D"]]
    word6 = "ABCD"
    result6 = solution.exist(board6, word6)
    print(f"测试6 - board={[['A', 'B'], ['C', 'D']]}, word='ABCD'")
    print(f"结果: {result6} (预期: False, 因为不能斜着走)")
    print()

    # 额外测试用例7: 2x2网格中找到路径
    board7 = [["A", "B"], ["C", "D"]]
    word7 = "AB"
    result7 = solution.exist(board7, word7)
    print(f"测试7 - board={[['A', 'B'], ['C', 'D']]}, word='AB'")
    print(f"结果: {result7} (预期: True)")


if __name__ == "__main__":
    test_word_search()
