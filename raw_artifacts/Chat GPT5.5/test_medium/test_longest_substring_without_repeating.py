from typing import Dict
import random
import string


# ======================================
# Solution 1: HashMap Sliding Window
# ======================================

def length_of_longest_substring(s: str) -> int:

    char_map: Dict[str, int] = {}

    start = 0
    max_length = 0


    for end in range(len(s)):

        current_char = s[end]


        if current_char in char_map and char_map[current_char] >= start:
            start = char_map[current_char] + 1


        char_map[current_char] = end


        max_length = max(
            max_length,
            end - start + 1
        )


    return max_length



# ======================================
# Solution 2: Set Sliding Window
# ======================================

def length_of_longest_substring_set(s: str) -> int:

    char_set = set()

    left = 0
    max_length = 0


    for right in range(len(s)):

        while s[right] in char_set:

            char_set.remove(s[left])

            left += 1


        char_set.add(s[right])


        max_length = max(
            max_length,
            right - left + 1
        )


    return max_length



# ======================================
# Brute Force 验证函数
# 用于随机测试比较结果
# ======================================

def brute_force(s: str) -> int:

    max_length = 0


    for i in range(len(s)):

        visited = set()


        for j in range(i, len(s)):

            if s[j] in visited:
                break


            visited.add(s[j])


            max_length = max(
                max_length,
                j - i + 1
            )


    return max_length



# ======================================
# 官方示例测试
# ======================================

def test_examples():

    test_cases = [

        ("abcabcbb", 3),

        ("bbbbb", 1),

        ("pwwkew", 3)

    ]


    for s, expected in test_cases:

        result1 = length_of_longest_substring(s)

        result2 = length_of_longest_substring_set(s)


        assert result1 == expected, (
            f"HashMap failed: {s}, "
            f"expected {expected}, got {result1}"
        )


        assert result2 == expected, (
            f"Set failed: {s}, "
            f"expected {expected}, got {result2}"
        )


    print("Example tests passed!")



# ======================================
# 边界测试
# ======================================

def test_edge_cases():


    cases = [

        ("", 0),

        ("a", 1),

        ("aaaa", 1),

        ("abcdef", 6),

        (" ", 1),

        ("1234567890", 10),

        ("a b c", 3),

        ("!@#$%^", 6),

        ("abba", 2),

        ("dvdf", 3)

    ]


    for s, expected in cases:


        assert length_of_longest_substring(s) == expected


        assert length_of_longest_substring_set(s) == expected



    print("Edge tests passed!")



# ======================================
# 随机测试
# 对比暴力解
# ======================================

def random_test():

    print("Running random tests...")


    chars = (
        string.ascii_letters
        + string.digits
        + string.punctuation
        + " "
    )


    for _ in range(1000):

        length = random.randint(0, 30)


        s = "".join(
            random.choice(chars)
            for _ in range(length)
        )


        expected = brute_force(s)


        result1 = length_of_longest_substring(s)

        result2 = length_of_longest_substring_set(s)



        assert result1 == expected, (
            f"HashMap wrong\n"
            f"s={s}\n"
            f"expected={expected}\n"
            f"got={result1}"
        )


        assert result2 == expected, (
            f"Set wrong\n"
            f"s={s}\n"
            f"expected={expected}\n"
            f"got={result2}"
        )


    print("Random tests passed!")



# ======================================
# 大规模性能测试
# 验证 5*10^4 长度限制
# ======================================

def performance_test():

    print("Running performance test...")


    s = "".join(
        random.choice(
            string.ascii_letters
        )
        for _ in range(50000)
    )


    result1 = length_of_longest_substring(s)

    result2 = length_of_longest_substring_set(s)


    assert result1 == result2


    print(
        "Performance test passed!",
        "Answer:",
        result1
    )



# ======================================
# Main
# ======================================

if __name__ == "__main__":


    test_examples()


    test_edge_cases()


    random_test()


    performance_test()


    print(
        "\n=============================="
    )

    print(
        "All tests passed successfully!"
    )

    print(
        "=============================="
    )