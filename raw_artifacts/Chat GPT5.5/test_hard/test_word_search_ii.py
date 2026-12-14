# ==========================
# Trie
# ==========================

class TrieNode(object):

    def __init__(self):

        self.value = None

        self.links = [None] * 26




class Trie(object):

    def __init__(self):

        self.root = TrieNode()



    def insert(self, word):

        curr = self.root


        for ch in word:


            index = ord(ch) - ord('a')


            if curr.links[index] is None:

                curr.links[index] = TrieNode()



            curr = curr.links[index]



        curr.value = word





# ==========================
# Solution
# ==========================

class Solution(object):


    def helper(
            self,
            x,
            y,
            board,
            node,
            result
    ):



        if node.value is not None:


            result.add(node.value)


            # 防止重复搜索

            node.value = None



        directions = [

            (1,0),

            (-1,0),

            (0,1),

            (0,-1)

        ]



        for dx, dy in directions:


            nx = x + dx

            ny = y + dy



            if (

                0 <= nx < len(board)

                and

                0 <= ny < len(board[0])

                and

                board[nx][ny] != "#"

            ):


                index = ord(board[nx][ny]) - ord('a')


                if node.links[index]:


                    ch = board[nx][ny]


                    board[nx][ny] = "#"



                    self.helper(

                        nx,

                        ny,

                        board,

                        node.links[index],

                        result

                    )



                    board[nx][ny] = ch





    def findWords(self, board, words):


        if not board or not words:

            return []



        trie = Trie()



        for word in words:

            trie.insert(word)



        result = set()



        root = trie.root



        for i in range(len(board)):


            for j in range(len(board[0])):


                index = ord(board[i][j]) - ord('a')


                if root.links[index]:


                    ch = board[i][j]


                    board[i][j] = "#"



                    self.helper(

                        i,

                        j,

                        board,

                        root.links[index],

                        result

                    )



                    board[i][j] = ch



        return list(result)





# ==========================
# 测试代码
# ==========================

def test_findWords():


    solution = Solution()



    test_cases = [


        # Example 1

        {

            "board":

            [
                ["o","a","a","n"],

                ["e","t","a","e"],

                ["i","h","k","r"],

                ["i","f","l","v"]

            ],

            "words":

            [
                "oath",
                "pea",
                "eat",
                "rain"
            ],

            "expected":

            [
                "eat",
                "oath"
            ]

        },



        # Example 2

        {

            "board":

            [
                ["a","b"],

                ["c","d"]

            ],

            "words":

            [
                "abcb"
            ],

            "expected":

            []

        },



        # 单个字符

        {

            "board":

            [
                ["a"]
            ],

            "words":

            [
                "a"
            ],

            "expected":

            [
                "a"
            ]

        },



        # 多个单词

        {

            "board":

            [
                ["a","b"],

                ["c","d"]

            ],

            "words":

            [
                "ab",

                "ac",

                "bd",

                "abcd"

            ],

            "expected":

            [
                "ab",

                "ac",

                "bd"

            ]

        },



        # 重复路径不能使用

        {

            "board":

            [
                ["a","a"]

            ],

            "words":

            [
                "aaa"

            ],

            "expected":

            []

        }



    ]



    for case in test_cases:


        board = case["board"]

        words = case["words"]

        expected = case["expected"]



        result = solution.findWords(

            board,

            words

        )



        result.sort()

        expected.sort()



        print(

            "\nBoard:",

            board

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

            f"Board:{board}\n"

            f"Words:{words}\n"

            f"Expected:{expected}\n"

            f"Got:{result}"

        )



    print(

        "\nAll test cases passed!"

    )





# ==========================
# 运行测试
# ==========================

if __name__ == "__main__":

    test_findWords()