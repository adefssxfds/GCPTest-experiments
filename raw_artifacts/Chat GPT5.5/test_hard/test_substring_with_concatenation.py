from collections import Counter


# ==========================
# Solution
# ==========================

class Solution(object):

    def findSubstring(self, s, words):

        if not s or not words:

            return []


        word_len = len(words[0])

        word_count = len(words)

        total_len = word_len * word_count



        if len(s) < total_len:

            return []



        need = Counter(words)


        result = []



        # 分 word_len 个偏移开始滑动

        for offset in range(word_len):


            left = offset

            right = offset

            window = {}

            count = 0



            while right + word_len <= len(s):


                word = s[right:right + word_len]


                right += word_len



                if word in need:


                    if word in window:

                        window[word] += 1

                    else:

                        window[word] = 1



                    count += 1



                    # 单词数量超出限制

                    while window[word] > need[word]:

                        left_word = s[left:left + word_len]

                        window[left_word] -= 1

                        left += word_len

                        count -= 1



                    # 找到答案

                    if count == word_count:

                        result.append(left)



                        # 移动一次继续寻找

                        left_word = s[left:left + word_len]

                        window[left_word] -= 1

                        left += word_len

                        count -= 1



                else:


                    window.clear()

                    count = 0

                    left = right



        return result





# ==========================
# 测试代码
# ==========================

def test_findSubstring():


    solution = Solution()



    test_cases = [


        # Example 1

        {
            "s":
            "barfoothefoobarman",

            "words":
            [
                "foo",
                "bar"
            ],

            "expected":
            [
                0,
                9
            ]
        },



        # Example 2

        {
            "s":
            "wordgoodgoodgoodbestword",

            "words":
            [
                "word",
                "good",
                "best",
                "word"
            ],

            "expected":
            []
        },



        # Example 3

        {
            "s":
            "barfoofoobarthefoobarman",

            "words":
            [
                "bar",
                "foo",
                "the"
            ],

            "expected":
            [
                6,
                9,
                12
            ]
        },



        # 单词一次出现

        {
            "s":
            "aaaaaa",

            "words":
            [
                "aa",
                "aa"
            ],

            "expected":
            [
                0,
                1,
                2
            ]
        },



        # 没有匹配

        {
            "s":
            "abcdef",

            "words":
            [
                "gh"
            ],

            "expected":
            []
        },



        # 一个word

        {
            "s":
            "hellohello",

            "words":
            [
                "hello"
            ],

            "expected":
            [
                0,
                5
            ]
        },



        # 重复word

        {
            "s":
            "barbarfoo",

            "words":
            [
                "bar",
                "bar",
                "foo"
            ],

            "expected":
            [
                0
            ]
        },



        # 顺序不同也可以

        {
            "s":
            "catdogdogcat",

            "words":
            [
                "cat",
                "dog"
            ],

            "expected":
            [
                0,
                6
            ]
        }

    ]



    for case in test_cases:


        s = case["s"]

        words = case["words"]

        expected = case["expected"]



        result = solution.findSubstring(
            s,
            words
        )



        result.sort()

        expected.sort()



        print(
            "\nInput:",
            s,
            words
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
            f"words={words}\n"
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

    test_findSubstring()