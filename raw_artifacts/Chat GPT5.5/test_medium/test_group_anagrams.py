from typing import List, Dict
from collections import defaultdict


# =====================================
# 被测试代码
# =====================================

def group_anagrams(strs: List[str]) -> List[List[str]]:

    anagram_groups = defaultdict(list)

    for s in strs:
        key = ''.join(sorted(s))
        anagram_groups[key].append(s)

    return list(anagram_groups.values())



def group_anagrams_counting(strs: List[str]) -> List[List[str]]:

    anagram_groups = defaultdict(list)

    for s in strs:

        char_count = [0] * 26

        for char in s:
            char_count[ord(char) - ord('a')] += 1

        key = tuple(char_count)

        anagram_groups[key].append(s)


    return list(anagram_groups.values())



def group_anagrams_prime(strs: List[str]):

    primes = [
        2, 3, 5, 7, 11, 13,
        17, 19, 23, 29, 31, 37,
        41, 43, 47, 53, 59, 61,
        67, 71, 73, 79, 83, 89,
        97, 101
    ]


    anagram_groups = defaultdict(list)


    for s in strs:

        key = 1

        for char in s:

            key *= primes[
                ord(char)-ord('a')
            ]

        anagram_groups[key].append(s)


    return list(anagram_groups.values())



# =====================================
# 标准化结果
# =====================================

def normalize(groups):

    """
    解决:
    1. 外层顺序不同
    2. 内层顺序不同

    """

    return sorted(
        [
            tuple(sorted(group))
            for group in groups
        ]
    )



# =====================================
# 测试代码
# =====================================

def test_group_anagrams():


    methods = [
        group_anagrams,
        group_anagrams_counting,
        group_anagrams_prime
    ]


    test_cases = [

        # Example 1
        (
            [
                "eat",
                "tea",
                "tan",
                "ate",
                "nat",
                "bat"
            ],
            [
                [
                    "eat",
                    "tea",
                    "ate"
                ],
                [
                    "tan",
                    "nat"
                ],
                [
                    "bat"
                ]
            ]
        ),


        # Example 2
        (
            [
                ""
            ],
            [
                [
                    ""
                ]
            ]
        ),


        # Example 3
        (
            [
                "a"
            ],
            [
                [
                    "a"
                ]
            ]
        ),


        # 多个重复字母
        (
            [
                "aaa",
                "aaa",
                "aa"
            ],
            [
                [
                    "aaa",
                    "aaa"
                ],
                [
                    "aa"
                ]
            ]
        ),


        # 全部都是异构词
        (
            [
                "abc",
                "def",
                "ghi"
            ],
            [
                [
                    "abc"
                ],
                [
                    "def"
                ],
                [
                    "ghi"
                ]
            ]
        ),


        # 大小不同长度
        (
            [
                "listen",
                "silent",
                "enlist",
                "google"
            ],
            [
                [
                    "listen",
                    "silent",
                    "enlist"
                ],
                [
                    "google"
                ]
            ]
        ),


        # 空字符串混合
        (
            [
                "",
                "",
                "a"
            ],
            [
                [
                    "",
                    ""
                ],
                [
                    "a"
                ]
            ]
        ),


        # 复杂测试
        (
            [
                "eat",
                "tea",
                "ate",
                "bat",
                "tab",
                "abt",
                "tan",
                "ant"
            ],
            [
                [
                    "eat",
                    "tea",
                    "ate"
                ],
                [
                    "bat",
                    "tab",
                    "abt"
                ],
                [
                    "tan",
                    "ant"
                ]
            ]
        )

    ]



    # 固定测试

    for strs, expected in test_cases:


        expected = normalize(expected)


        for method in methods:


            result = method(strs)

            result = normalize(result)



            print("====================")
            print("Method:", method.__name__)
            print("Input:", strs)
            print("Output:", result)
            print("Expected:", expected)



            assert result == expected, (

                "\nTest Failed!\n"
                f"Method={method.__name__}\n"
                f"Input={strs}\n"
                f"Expected={expected}\n"
                f"Got={result}"

            )


    print("\nFixed tests passed!")



    # =================================
    # 随机测试
    # 三个方法互相验证
    # =================================

    import random
    import string


    for _ in range(200):


        n = random.randint(1,30)


        strs = []


        for _ in range(n):

            length = random.randint(0,8)

            word = ''.join(
                random.choice(
                    string.ascii_lowercase[:5]
                )
                for _ in range(length)
            )

            strs.append(word)



        result1 = normalize(
            group_anagrams(strs)
        )


        result2 = normalize(
            group_anagrams_counting(strs)
        )


        result3 = normalize(
            group_anagrams_prime(strs)
        )



        assert result1 == result2 == result3, (

            "\nRandom test failed!\n"
            f"Input={strs}\n"
            f"sort={result1}\n"
            f"count={result2}\n"
            f"prime={result3}"

        )



    print("Random tests passed!")

    print("\nAll test cases passed!")



# =====================================
# 运行
# =====================================

if __name__ == "__main__":
    test_group_anagrams()