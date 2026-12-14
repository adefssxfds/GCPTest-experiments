# ==========================
# Solution
# ==========================

class Solution(object):

    def wordBreak(self, s, wordDict):

        wordSet = set(wordDict)


        memo = {}



        def dfs(start):


            # 已经计算过

            if start in memo:

                return memo[start]



            result = []



            # 到达字符串末尾

            if start == len(s):

                return [""]



            for end in range(start + 1, len(s)+1):


                word = s[start:end]


                if word in wordSet:


                    next_parts = dfs(end)



                    for part in next_parts:


                        if part:

                            result.append(
                                word + " " + part
                            )

                        else:

                            result.append(
                                word
                            )



            memo[start] = result


            return result



        return dfs(0)





# ==========================
# 测试代码
# ==========================

def test_wordBreak():


    solution = Solution()



    test_cases = [



        # Example 1

        {
            "s":
            "catsanddog",

            "wordDict":
            [
                "cat",
                "cats",
                "and",
                "sand",
                "dog"
            ],

            "expected":
            [
                "cats and dog",
                "cat sand dog"
            ]
        },



        # Example 2

        {
            "s":
            "pineapplepenapple",

            "wordDict":
            [
                "apple",
                "pen",
                "applepen",
                "pine",
                "pineapple"
            ],

            "expected":
            [
                "pine apple pen apple",
                "pineapple pen apple",
                "pine applepen apple"
            ]
        },



        # Example 3

        {
            "s":
            "catsandog",

            "wordDict":
            [
                "cats",
                "dog",
                "sand",
                "and",
                "cat"
            ],

            "expected":
            []
        },



        # 一个单词

        {
            "s":
            "leetcode",

            "wordDict":
            [
                "leet",
                "code"
            ],

            "expected":
            [
                "leet code"
            ]
        },



        # 重复使用单词

        {
            "s":
            "aaaa",

            "wordDict":
            [
                "a",
                "aa"
            ],

            "expected":
            [
                "a a a a",
                "a a aa",
                "a aa a",
                "aa a a",
                "aa aa"
            ]
        },



        # 无法分割

        {
            "s":
            "apple",

            "wordDict":
            [
                "pear"
            ],

            "expected":
            []
        }



    ]



    for case in test_cases:


        s = case["s"]

        wordDict = case["wordDict"]

        expected = case["expected"]



        result = solution.wordBreak(
            s,
            wordDict
        )



        result.sort()

        expected.sort()



        print(
            "\nInput:",
            s,
            wordDict
        )


        print(
            "Output:",
            result
        )


        print(
            "Expected:",
            expected
        )



        assert result == expected, (

            f"Test failed!\n"
            f"s={s}\n"
            f"wordDict={wordDict}\n"
            f"Expected={expected}\n"
            f"Got={result}"

        )



    print(
        "\nAll test cases passed!"
    )





# ==========================
# 运行测试
# ==========================

if __name__ == "__main__":

    test_wordBreak()