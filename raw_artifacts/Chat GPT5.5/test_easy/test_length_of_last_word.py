# =========================
# 被测试函数
# =========================

def length_of_last_word(s: str) -> int:

    i = len(s) - 1


    # 去除末尾空格
    while i >= 0 and s[i] == ' ':
        i -= 1


    length = 0


    # 统计最后一个单词长度
    while i >= 0 and s[i] != ' ':

        length += 1

        i -= 1


    return length



def length_of_last_word_split(s: str) -> int:

    return len(
        s.strip().split()[-1]
    )



# =========================
# 测试代码
# =========================

def test_length_of_last_word():


    test_cases = [

        # Example 1
        (
            "Hello World",
            5
        ),


        # Example 2
        (
            "   fly me   to   the moon  ",
            4
        ),


        # Example 3
        (
            "luffy is still joyboy",
            6
        ),


        # 单词一个
        (
            "Hello",
            5
        ),


        # 前后空格
        (
            "   Hello   ",
            5
        ),


        # 多个连续空格
        (
            "a  bb   ccc",
            3
        ),


        # 最后单词长度为1
        (
            "hello world a",
            1
        ),


        # 长字符串
        (
            "abcdefghijklmnopqrstuvwxyz",
            26
        ),


        # 最大长度测试
        (
            "a " * 5000,
            1
        )

    ]


    methods = [

        length_of_last_word,

        length_of_last_word_split

    ]



    for s, expected in test_cases:


        print(
            "\nTesting:",
            repr(s[:50])
        )


        results = []


        for method in methods:


            result = method(s)


            results.append(result)


            print(
                method.__name__,
                "=>",
                result
            )


            # 验证答案

            assert result == expected, (
                f"{method.__name__} failed: "
                f"expected {expected}, "
                f"got {result}"
            )


        # 两个实现结果一致

        assert len(set(results)) == 1



    print(
        "\nAll length of last word tests passed!"
    )



# =========================
# 执行测试
# =========================

if __name__ == "__main__":

    test_length_of_last_word()