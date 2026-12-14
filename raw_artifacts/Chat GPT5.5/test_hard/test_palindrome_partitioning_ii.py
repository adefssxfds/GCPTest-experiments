class Solution(object):
    def minCut(self, s):
      
        if not s:
            return 0

        P = [[False for _ in range(len(s))] for _ in range(len(s))]
        cuts = [0 for _ in range(len(s))]

        for index in range(len(s)):
            P[index][index] = True

        for length in range(2, len(s)+1):
            for i in range(len(s)-length+1):
                j = i+length - 1

                if length == 2:
                    P[i][j] = s[i] == s[j]
                else:
                    P[i][j] = (s[i] == s[j]) and P[i+1][j-1]

        for index in range(len(s)):
            if P[0][index]:
                cuts[index] = 0
            else:
                cuts[index] = float('inf')
                for j in range(index):
                    if P[j+1][index] and (cuts[index] > 1 + cuts[j]):
                        cuts[index] = 1 + cuts[j]

        return cuts[len(s)-1]


# ==============================
# 测试代码
# ==============================

def test_min_cut():

    solution = Solution()

    test_cases = [
        # LeetCode Example 1
        {
            "input": "aab",
            "expected": 1
        },

        # LeetCode Example 2
        {
            "input": "a",
            "expected": 0
        },

        # 空字符串
        {
            "input": "",
            "expected": 0
        },

        # 已经是回文
        {
            "input": "racecar",
            "expected": 0
        },

        # 每个字符都不同
        {
            "input": "abc",
            "expected": 2
        },

        # 多种切割方式
        {
            "input": "aabb",
            "expected": 1
        },

        # 长回文 + 非回文
        {
            "input": "abbae",
            "expected": 1
        },

        # 复杂情况
        {
            "input": "cabababcbc",
            "expected": 3
        },

        # 全部相同字符
        {
            "input": "aaaa",
            "expected": 0
        },

        # 单字符重复组合
        {
            "input": "aaab",
            "expected": 1
        }
    ]


    for case in test_cases:

        s = case["input"]
        expected = case["expected"]

        result = solution.minCut(s)

        print(
            f"Input: {s!r}, "
            f"Output: {result}, "
            f"Expected: {expected}"
        )

        assert result == expected, (
            f"Test failed for input {s!r}: "
            f"expected {expected}, got {result}"
        )


    print("\nAll test cases passed!")


# ==============================
# 执行测试
# ==============================

if __name__ == "__main__":
    test_min_cut()