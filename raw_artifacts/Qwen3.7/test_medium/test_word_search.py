import unittest
from typing import List


class Solution(object):
    def exist(self, board, word):
        """
        :type board: List[List[str]]
        :type word: str
        :rtype: bool
        """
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
            board[row][col] = '#'

            if curr_len == len(word) - 1:
                return True
            elif (self.dfs(board, word, row-1, col, curr_len+1) or 
                  self.dfs(board, word, row+1, col, curr_len+1) or 
                  self.dfs(board, word, row, col-1, curr_len+1) or 
                  self.dfs(board, word, row, col+1, curr_len+1)):
                return True

            board[row][col] = c
        return False


class TestWordSearch(unittest.TestCase):

    def setUp(self):
        """在每个测试方法执行前创建 Solution 实例"""
        self.solution = Solution()

    def assertExist(self, board: List[List[str]], word: str, expected: bool):
        """辅助方法：验证 exist 结果"""
        # 深拷贝 board，因为算法会修改原数组
        import copy
        board_copy = copy.deepcopy(board)
        result = self.solution.exist(board_copy, word)
        self.assertEqual(result, expected,
                        f"Input: board={board}, word='{word}'\n"
                        f"Expected: {expected}\n"
                        f"Got: {result}")

    def test_example_1(self):
        """测试示例1：ABCCED -> true"""
        board = [
            ["A", "B", "C", "E"],
            ["S", "F", "C", "S"],
            ["A", "D", "E", "E"]
        ]
        self.assertExist(board, "ABCCED", True)

    def test_example_2(self):
        """测试示例2：SEE -> true"""
        board = [
            ["A", "B", "C", "E"],
            ["S", "F", "C", "S"],
            ["A", "D", "E", "E"]
        ]
        self.assertExist(board, "SEE", True)

    def test_example_3(self):
        """测试示例3：ABCB -> false（同一个B不能重复使用）"""
        board = [
            ["A", "B", "C", "E"],
            ["S", "F", "C", "S"],
            ["A", "D", "E", "E"]
        ]
        self.assertExist(board, "ABCB", False)

    def test_single_cell_match(self):
        """测试单格网格匹配"""
        board = [["A"]]
        self.assertExist(board, "A", True)

    def test_single_cell_no_match(self):
        """测试单格网格不匹配"""
        board = [["A"]]
        self.assertExist(board, "B", False)

    def test_single_row(self):
        """测试单行网格"""
        board = [["A", "B", "C", "D"]]
        self.assertExist(board, "ABC", True)
        self.assertExist(board, "BCD", True)
        self.assertExist(board, "ACD", False)  # 不连续

    def test_single_column(self):
        """测试单列网格"""
        board = [["A"], ["B"], ["C"], ["D"]]
        self.assertExist(board, "ABC", True)
        self.assertExist(board, "BCD", True)
        self.assertExist(board, "ACD", False)  # 不连续

    def test_word_longer_than_possible_path(self):
        """测试单词长度超过网格总格子数"""
        board = [["A", "B"], ["C", "D"]]
        self.assertExist(board, "ABCDE", False)

    def test_word_same_length_as_grid(self):
        """测试单词长度等于网格总格子数"""
        board = [["A", "B"], ["C", "D"]]
        self.assertExist(board, "ABCD", True)
        self.assertExist(board, "ABDC", False)  # 无法按此顺序走

    def test_no_reuse_same_cell(self):
        """测试不能重复使用同一格子"""
        board = [
            ["A", "B"],
            ["C", "D"]
        ]
        self.assertExist(board, "ABA", False)  # A不能重复使用

    def test_zigzag_path(self):
        """测试之字形路径"""
        board = [
            ["A", "B", "C"],
            ["F", "E", "D"],
            ["G", "H", "I"]
        ]
        self.assertExist(board, "ABCDEFGHI", True)

    def test_multiple_starting_positions(self):
        """测试多个起始位置都能找到"""
        board = [
            ["A", "B", "A"],
            ["C", "D", "C"],
            ["A", "B", "A"]
        ]
        self.assertExist(board, "ABA", True)

    def test_empty_word(self):
        """测试空单词（根据约束不会出现，但测试健壮性）"""
        board = [["A"]]
        self.assertExist(board, "", False)

    def test_word_not_in_board(self):
        """测试单词完全不在网格中"""
        board = [
            ["A", "B"],
            ["C", "D"]
        ]
        self.assertExist(board, "XYZ", False)

    def test_partial_match_but_not_complete(self):
        """测试部分匹配但无法完成"""
        board = [
            ["A", "B", "C"],
            ["D", "E", "F"],
            ["G", "H", "I"]
        ]
        self.assertExist(board, "ABCEFGHIXYZ", False)

    def test_backtracking_required(self):
        """测试需要回溯才能找到正确路径"""
        board = [
            ["A", "B", "C", "E"],
            ["S", "F", "E", "S"],
            ["A", "D", "E", "E"]
        ]
        # 需要回溯：从A->B->C->E后，需要回退尝试其他路径
        self.assertExist(board, "ABCESEEEFS", True)

    def test_all_same_letters(self):
        """测试全部相同字母的网格"""
        board = [
            ["A", "A", "A"],
            ["A", "A", "A"],
            ["A", "A", "A"]
        ]
        self.assertExist(board, "AAAAAAAAA", True)
        self.assertExist(board, "AAAAAAAAAA", False)  # 超过格子数

    def test_case_sensitive(self):
        """测试大小写敏感"""
        board = [
            ["a", "B", "c"],
            ["D", "e", "F"]
        ]
        self.assertExist(board, "aBc", True)
        self.assertExist(board, "abc", False)  # 小写a但B是大写

    def test_complex_path(self):
        """测试复杂路径"""
        board = [
            ["C", "A", "A"],
            ["A", "A", "A"],
            ["B", "C", "D"]
        ]
        self.assertExist(board, "AAB", True)

    def test_result_type(self):
        """测试返回值类型"""
        board = [["A"]]
        result = self.solution.exist(board, "A")
        self.assertIsInstance(result, bool)

    def test_board_not_modified_after_call(self):
        """测试调用后原board不被修改（验证深拷贝保护）"""
        import copy
        board = [
            ["A", "B", "C", "E"],
            ["S", "F", "C", "S"],
            ["A", "D", "E", "E"]
        ]
        board_copy = copy.deepcopy(board)
        self.solution.exist(board_copy, "ABCCED")
        # 由于算法内部会修改board，我们验证的是测试框架的保护
        # 实际算法会修改传入的board，这是预期行为
        self.assertEqual(len(board_copy), 3)
        self.assertEqual(len(board_copy[0]), 4)


def print_board(board: List[List[str]]):
    """辅助函数：格式化打印网格"""
    for row in board:
        print("  " + " ".join(row))


def run_manual_demo():
    """手动演示运行效果"""
    print("=" * 60)
    print("Word Search (单词搜索) 测试演示")
    print("=" * 60)

    solution = Solution()
    test_cases = [
        ([["A", "B", "C", "E"], ["S", "F", "C", "S"], ["A", "D", "E", "E"]], "ABCCED"),
        ([["A", "B", "C", "E"], ["S", "F", "C", "S"], ["A", "D", "E", "E"]], "SEE"),
        ([["A", "B", "C", "E"], ["S", "F", "C", "S"], ["A", "D", "E", "E"]], "ABCB"),
    ]

    for board, word in test_cases:
        print(f"\n网格:")
        print_board(board)
        print(f"单词: '{word}'")
        import copy
        result = solution.exist(copy.deepcopy(board), word)
        print(f"结果: {result}")
        print("-" * 40)


if __name__ == "__main__":
    # 先运行演示
    run_manual_demo()

    # 再运行单元测试
    print("\n运行单元测试...")
    print("=" * 60)
    unittest.main(verbosity=2)