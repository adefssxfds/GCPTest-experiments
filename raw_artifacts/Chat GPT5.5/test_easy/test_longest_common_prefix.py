from typing import List


# =========================
# 被测试函数
# =========================

def longest_common_prefix(strs: List[str]) -> str:

    if not strs:
        return ""

    for i in range(len(strs[0])):

        char = strs[0][i]

        for j in range(1, len(strs)):

            if (
                i >= len(strs[j])
                or strs[j][i] != char
            ):
                return strs[0][:i]

    return strs[0]



def longest_common_prefix_horizontal(strs: List[str]) -> str:

    if not strs:
        return ""

    prefix = strs[0]

    for i in range(1, len(strs)):

        while not strs[i].startswith(prefix):

            prefix = prefix[:-1]

            if not prefix:
                return ""

    return prefix



def longest_common_prefix_divide_conquer(strs: List[str]) -> str:

    if not strs:
        return ""


    def common_prefix(s1, s2):

        min_len = min(
            len(s1),
            len(s2)
        )

        for i in range(min_len):

            if s1[i] != s2[i]:
                return s1[:i]

        return s1[:min_len]



    def lcp_helper(left, right):

        if left == right:
            return strs[left]


        mid = (left + right)//2


        left_prefix = lcp_helper(
            left,
            mid
        )

        right_prefix = lcp_helper(
            mid+1,
            right
        )


        return common_prefix(
            left_prefix,
            right_prefix
        )


    return lcp_helper(
        0,
        len(strs)-1
    )



def longest_common_prefix_trie(strs: List[str]) -> str:

    if not strs:
        return ""


    class TrieNode:

        def __init__(self):

            self.children = {}

            self.is_end = False



    root = TrieNode()


    for s in strs:

        node = root

        for char in s:

            if char not in node.children:
                node.children[char] = TrieNode()

            node = node.children[char]


        node.is_end = True



    prefix = []

    node = root


    while (
        len(node.children) == 1
        and not node.is_end
    ):

        char = next(
            iter(node.children)
        )

        prefix.append(char)

        node = node.children[char]


    return ''.join(prefix)



# =========================
# 测试代码
# =========================

def test_longest_common_prefix():


    test_cases = [

        # Example 1
        (
            [
                "flower",
                "flow",
                "flight"
            ],
            "fl"
        ),


        # Example 2
        (
            [
                "dog",
                "racecar",
                "car"
            ],
            ""
        ),


        # 单字符串

        (
            [
                "leetcode"
            ],
            "leetcode"
        ),


        # 空字符串

        (
            [
                ""
            ],
            ""
        ),


        # 完全相同

        (
            [
                "abc",
                "abc",
                "abc"
            ],
            "abc"
        ),


        # 一个字符串是另一个前缀

        (
            [
                "interview",
                "internet",
                "internal"
            ],
            "inte"
        ),


        # 只有第一个字符相同

        (
            [
                "apple",
                "ape",
                "april"
            ],
            "ap"
        ),


        # 无公共前缀

        (
            [
                "cat",
                "dog"
            ],
            ""
        ),


        # 最大规模测试

        (
            [
                "a" * 200,
                "a" * 200,
                "a" * 200
            ],
            "a" * 200
        )

    ]



    methods = [

        longest_common_prefix,

        longest_common_prefix_horizontal,

        longest_common_prefix_divide_conquer,

        longest_common_prefix_trie

    ]



    for strs, expected in test_cases:


        print(
            "\nTesting:",
            strs[:3]
        )


        results = []


        for method in methods:


            result = method(strs)


            results.append(result)


            print(
                method.__name__,
                "=>",
                result
            )


            assert result == expected, (
                f"{method.__name__} failed: "
                f"expected {expected}, "
                f"got {result}"
            )



        # 四种方法结果一致

        assert len(set(results)) == 1



    print(
        "\nAll longest common prefix tests passed!"
    )



# =========================
# 执行测试
# =========================

if __name__ == "__main__":

    test_longest_common_prefix()