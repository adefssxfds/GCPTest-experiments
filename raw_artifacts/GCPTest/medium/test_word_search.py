from word_search import Solution

def test_exist_abcced():
    board = [["A","B","C","E"],["S","F","C","S"],["A","D","E","E"]]
    word = "ABCCED"
    solution = Solution()
    assert solution.exist(board, word) == True

def test_exist_see():
    board = [["A","B","C","E"],["S","F","C","S"],["A","D","E","E"]]
    word = "SEE"
    solution = Solution()
    assert solution.exist(board, word) == True

def test_exist_abcb():
    board = [["A","B","C","E"],["S","F","C","S"],["A","D","E","E"]]
    word = "ABCB"
    solution = Solution()
    assert solution.exist(board, word) == False

def test_dfs_abcced_row_0_col_0():
    board = [["A","B","C","E"],["S","F","C","S"],["A","D","E","E"]]
    word = "ABCCED"
    solution = Solution()
    assert solution.dfs(board, word, 0, 0, 0) == True

def test_dfs_see_row_1_col_1():
    board = [["A","B","C","E"],["S","F","C","S"],["A","D","E","E"]]
    word = "SEE"
    solution = Solution()
    assert solution.dfs(board, word, 1, 1, 0) == True

def test_dfs_abcb_row_0_col_3():
    board = [["A","B","C","E"],["S","F","C","S"],["A","D","E","E"]]
    word = "ABCB"
    solution = Solution()
    assert solution.dfs(board, word, 0, 3, 0) == False