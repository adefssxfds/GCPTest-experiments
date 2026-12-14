from collections import deque, defaultdict


# ==========================
# Solution
# ==========================

class Solution(object):

    def ladderLength(self, beginWord, endWord, wordList):


        wordSet = set(wordList)



        # endWord不存在无法转换

        if endWord not in wordSet:

            return 0



        # 建立通配模式映射

        patterns = defaultdict(list)



        for word in wordSet:


            for i in range(len(word)):


                pattern = (

                    word[:i]

                    +

                    "_"

                    +

                    word[i+1:]

                )


                patterns[pattern].append(word)




        queue = deque()


        queue.append(
            (
                beginWord,
                1
            )
        )



        visited = set()


        visited.add(beginWord)



        while queue:



            word, steps = queue.popleft()



            if word == endWord:

                return steps




            for i in range(len(word)):



                pattern = (

                    word[:i]

                    +

                    "_"

                    +

                    word[i+1:]

                )



                for neighbor in patterns[pattern]:


                    if neighbor not in visited:


                        visited.add(neighbor)


                        queue.append(
                            (
                                neighbor,
                                steps + 1
                            )
                        )



                # 防止重复遍历

                patterns[pattern] = []



        return 0





# ==========================
# 测试代码
# ==========================

def test_ladderLength():


    solution = Solution()



    test_cases = [



        # Example 1

        {
            "beginWord":
            "hit",

            "endWord":
            "cog",

            "wordList":
            [
                "hot",
                "dot",
                "dog",
                "lot",
                "log",
                "cog"
            ],

            "expected":
            5
        },



        # Example 2

        {
            "beginWord":
            "hit",

            "endWord":
            "cog",

            "wordList":
            [
                "hot",
                "dot",
                "dog",
                "lot",
                "log"
            ],

            "expected":
            0
        },



        # 一个步骤

        {
            "beginWord":
            "hit",

            "endWord":
            "hot",

            "wordList":
            [
                "hot"
            ],

            "expected":
            2
        },



        # beginWord=endWord

        {
            "beginWord":
            "same",

            "endWord":
            "same",

            "wordList":
            [
                "same"
            ],

            "expected":
            1
        },



        # 无路径

        {
            "beginWord":
            "abc",

            "endWord":
            "xyz",

            "wordList":
            [
                "abd",
                "axy",
                "xyz"
            ],

            "expected":
            0
        },



        # 多路径选择最短

        {
            "beginWord":
            "red",

            "endWord":
            "tax",

            "wordList":
            [
                "ted",
                "tex",
                "red",
                "tax",
                "tad",
                "den",
                "rex",
                "pee"
            ],

            "expected":
            4
        }



    ]



    for case in test_cases:


        beginWord = case["beginWord"]

        endWord = case["endWord"]

        wordList = case["wordList"]

        expected = case["expected"]



        result = solution.ladderLength(

            beginWord,

            endWord,

            wordList

        )



        print(

            f"\nInput:"
            f" {beginWord}->{endWord}"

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
            f"beginWord={beginWord}\n"
            f"endWord={endWord}\n"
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

    test_ladderLength()