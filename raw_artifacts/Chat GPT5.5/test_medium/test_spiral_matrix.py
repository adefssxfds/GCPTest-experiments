class Solution(object):
    def spiralOrder(self, matrix):
        if not matrix:
            return []

        R, C = len(matrix), len(matrix[0])
        dr = [0, 1, 0, -1]
        dc = [1, 0, -1, 0]

        result = []
        seen = [[False] * C for _ in range(R)]

        row = 0
        col = 0
        di = 0

        for _ in range(R * C):
            result.append(matrix[row][col])
            seen[row][col] = True

            rr, cc = row + dr[di], col + dc[di]

            if 0 <= rr < R and 0 <= cc < C and not seen[rr][cc]:
                row, col = rr, cc
            else:
                di = (di + 1) % 4
                row, col = row + dr[di], col + dc[di]

        return result


# =======================
# 测试代码
# =======================

def test_spiral_order():
    solution = Solution()

    test_cases = [
        {
            "input": [[1, 2, 3],
                      [4, 5, 6],
                      [7, 8, 9]],
            "expected": [1, 2, 3, 6, 9, 8, 7, 4, 5]
        },

        {
            "input": [[1, 2, 3, 4],
                      [5, 6, 7, 8],
                      [9, 10, 11, 12]],
            "expected": [1, 2, 3, 4, 8, 12, 11, 10, 9, 5, 6, 7]
        },

        {
            "input": [[1]],
            "expected": [1]
        },

        {
            "input": [[1, 2, 3, 4]],
            "expected": [1, 2, 3, 4]
        },

        {
            "input": [[1],
                      [2],
                      [3],
                      [4]],
            "expected": [1, 2, 3, 4]
        },

        {
            "input": [[1, 2],
                      [3, 4]],
            "expected": [1, 2, 4, 3]
        },

        {
            "input": [[1, 2, 3],
                      [4, 5, 6]],
            "expected": [1, 2, 3, 6, 5, 4]
        },

        {
            "input": [[1, 2],
                      [3, 4],
                      [5, 6]],
            "expected": [1, 2, 4, 6, 5, 3]
        },

        {
            "input": [],
            "expected": []
        }
    ]


    passed = 0

    for i, case in enumerate(test_cases):
        result = solution.spiralOrder(case["input"])

        if result == case["expected"]:
            print(f"Test {i + 1}: Passed ✅")
            passed += 1
        else:
            print(f"Test {i + 1}: Failed ❌")
            print("Input:", case["input"])
            print("Output:", result)
            print("Expected:", case["expected"])

    print("\n===================")
    print(f"Passed {passed}/{len(test_cases)} tests")
    print("===================")


# 运行测试
test_spiral_order()