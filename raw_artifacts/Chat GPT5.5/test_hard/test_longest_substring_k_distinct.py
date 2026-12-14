class Solution(object):

    def lengthOfLongestSubstringKDistinct(self, S, K):

        charMapping = {}
        start = 0
        result = 0


        for end, s in enumerate(S):

            if s in charMapping:

                charMapping[s] += 1

            else:

                charMapping[s] = 1



            if len(charMapping) <= K:

                result = max(
                    result,
                    end - start + 1
                )


            else:

                while len(charMapping) > K:

                    character = S[start]

                    freq = charMapping[character]


                    if freq == 1:

                        del charMapping[character]

                    else:

                        charMapping[character] -= 1


                    start += 1



        return result



# ==========================
# 测试代码
# ==========================

def test_length_of_longest_substring_k_distinct():


    solution = Solution()


    test_cases = [

        # 示例测试
        (
            "eceba",
            2,
            3
        ),


        (
            "aa",
            1,
            2
        ),


        # 题目代码测试
        (
            "abcadcacacaca",
            3,
            11
        ),


        # 空字符串
        (
            "",
            3,
            0
        ),


        # 单字符
        (
            "a",
            1,
            1
        ),


        # k=0
        (
            "abc",
            0,
            0
        ),


        # 全部相同字符
        (
            "aaaaaa",
            1,
            6
        ),


        # k 大于字符种类
        (
            "abc",
            10,
            3
        ),


        # 只有一个不同字符
        (
            "bbbbba",
            1,
            5
        ),


        # 多字符重复
        (
            "abaccc",
            2,
            4
        ),


        # 需要移动窗口
        (
            "aabbcc",
            2,
            4
        ),


        # 长字符串
        (
            "abcbbbbcccbdddadacb",
            2,
            10
        ),


        # 大小写区分
        (
            "aAbBc",
            2,
            2
        )
    ]



    for s, k, expected in test_cases:


        result = solution.lengthOfLongestSubstringKDistinct(
            s,
            k
        )


        print(
            f"s = {s}, k = {k}"
        )

        print(
            f"Output   : {result}"
        )

        print(
            f"Expected : {expected}"
        )

        print("------------------------")


        assert result == expected, (

            f"Test failed!\n"
            f"s={s}\n"
            f"k={k}\n"
            f"Expected={expected}\n"
            f"Got={result}"

        )


    print(
        "All lengthOfLongestSubstringKDistinct tests passed!"
    )



# ==========================
# 运行测试
# ==========================

if __name__ == "__main__":

    test_length_of_longest_substring_k_distinct()