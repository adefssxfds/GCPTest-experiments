from typing import List, Set


# ==========================
# 方法1：普通DP
# ==========================

def word_break(s: str, word_dict: List[str]) -> bool:

    if not s or not word_dict:
        return False

    word_set: Set[str] = set(word_dict)
    n = len(s)

    dp = [False] * (n + 1)
    dp[0] = True

    for i in range(1, n + 1):

        for j in range(i):

            if dp[j] and s[j:i] in word_set:
                dp[i] = True
                break

    return dp[n]


# ==========================
# 方法2：优化DP
# ==========================

def word_break_optimized(s: str, word_dict: List[str]):

    word_set = set(word_dict)

    dp = [False] * (len(s) + 1)
    dp[0] = True

    for i in range(1, len(s) + 1):

        for j in range(i - 1, -1, -1):

            if dp[j] and s[j:i] in word_set:
                dp[i] = True
                break

    return dp[len(s)]


# ==========================
# 方法3：记忆化搜索
# ==========================

def word_break_memoization(s: str, word_dict: List[str]):

    word_set = set(word_dict)

    memo = {}

    def can_break(start):

        if start == len(s):
            return True

        if start in memo:
            return memo[start]

        for end in range(start + 1, len(s) + 1):

            if s[start:end] in word_set and can_break(end):
                memo[start] = True
                return True

        memo[start] = False
        return False


    return can_break(0)



# ==========================
# 测试代码
# ==========================

def test_word_break():

    test_cases = [

        {
            "s": "leetcode",
            "wordDict": ["leet", "code"],
            "expected": True
        },

        {
            "s": "applepenapple",
            "wordDict": ["apple", "pen"],
            "expected": True
        },

        {
            "s": "catsandog",
            "wordDict": ["cats", "dog", "sand", "and", "cat"],
            "expected": False
        },

        {
            "s": "cars",
            "wordDict": ["car", "ca", "rs"],
            "expected": True
        },

        {
            "s": "aaaaaaa",
            "wordDict": ["aaaa", "aaa"],
            "expected": True
        },

        {
            "s": "catsanddog",
            "wordDict": [
                "cats",
                "dog",
                "sand",
                "and",
                "cat"
            ],
            "expected": True
        },

        {
            "s": "abcd",
            "wordDict": [
                "a",
                "abc",
                "b",
                "cd"
            ],
            "expected": True
        },

        {
            "s": "abcd",
            "wordDict": [
                "ab",
                "abc",
                "cd"
            ],
            "expected": True
        },

        {
            "s": "a",
            "wordDict": [],
            "expected": False
        },

        {
            "s": "a",
            "wordDict": ["a"],
            "expected": True
        },

        {
            "s": "aaaaaaaab",
            "wordDict": [
                "aaaa",
                "aaa"
            ],
            "expected": False
        }
    ]


    functions = [
        ("DP", word_break),
        ("Optimized DP", word_break_optimized),
        ("Memoization", word_break_memoization)
    ]


    for name, func in functions:

        print("\n======================")
        print(name)
        print("======================")

        passed = 0

        for i, case in enumerate(test_cases):

            result = func(
                case["s"],
                case["wordDict"]
            )

            if result == case["expected"]:
                print(f"Test {i+1}: Passed ✅")
                passed += 1

            else:
                print(f"Test {i+1}: Failed ❌")
                print("Input:", case["s"])
                print("WordDict:", case["wordDict"])
                print("Output:", result)
                print("Expected:", case["expected"])


        print("----------------------")
        print(f"{name}: Passed {passed}/{len(test_cases)}")
        print("----------------------")



# 运行测试
test_word_break()