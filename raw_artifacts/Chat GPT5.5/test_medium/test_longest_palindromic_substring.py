# ==============================
# 被测试代码
# ==============================

def longest_palindrome(s: str) -> str:

    if not s:
        return ""

    start = 0
    max_len = 1


    def expand_around_center(left, right):

        while (
            left >= 0
            and right < len(s)
            and s[left] == s[right]
        ):
            left -= 1
            right += 1

        return right - left - 1


    for i in range(len(s)):

        len1 = expand_around_center(i, i)

        len2 = expand_around_center(i, i+1)

        current_max = max(len1, len2)


        if current_max > max_len:

            max_len = current_max

            start = i - (current_max - 1)//2


    return s[start:start+max_len]



def longest_palindrome_dp(s: str) -> str:

    if not s:
        return ""

    n = len(s)

    dp = [
        [False]*n
        for _ in range(n)
    ]


    start = 0
    max_len = 1


    for i in range(n):

        dp[i][i] = True



    for i in range(n-1):

        if s[i] == s[i+1]:

            dp[i][i+1] = True

            start = i
            max_len = 2



    for length in range(3,n+1):

        for i in range(n-length+1):

            j = i+length-1


            if s[i] == s[j] and dp[i+1][j-1]:

                dp[i][j] = True


                if length > max_len:

                    start = i
                    max_len = length



    return s[start:start+max_len]



def longest_palindrome_manacher(s: str):

    if not s:
        return ""


    processed = '#'.join('^{}$'.format(s))


    n = len(processed)

    P = [0]*n


    center = right = 0


    for i in range(1,n-1):

        mirror = 2*center-i


        if i < right:

            P[i] = min(
                right-i,
                P[mirror]
            )


        while (
            processed[i+P[i]+1]
            ==
            processed[i-P[i]-1]
        ):
            P[i]+=1



        if i+P[i] > right:

            center,right = (
                i,
                i+P[i]
            )


    max_len = max(P)

    center_index = P.index(max_len)


    start = (
        center_index-max_len
    )//2


    return s[start:start+max_len]



# ==============================
# 辅助函数
# ==============================

def is_palindrome(s):

    return s == s[::-1]



# 暴力求真实最长长度

def brute_force_length(s):

    max_len = 0


    for i in range(len(s)):

        for j in range(i,len(s)):

            sub = s[i:j+1]

            if is_palindrome(sub):

                max_len=max(
                    max_len,
                    len(sub)
                )


    return max_len



# ==============================
# 测试代码
# ==============================

def test_longest_palindrome():


    methods = [

        longest_palindrome,

        longest_palindrome_dp,

        longest_palindrome_manacher

    ]



    test_cases = [

        "babad",

        "cbbd",

        "a",

        "aaaa",

        "abcde",

        "racecar",

        "abacdfgdcaba",

        "123454321",

        "aabbcc",

        "bb"

    ]



    for s in test_cases:


        expected_length = brute_force_length(s)



        print("====================")
        print("Input:",s)
        print(
            "Expected length:",
            expected_length
        )



        for method in methods:


            result = method(s)



            print(
                method.__name__,
                "=>",
                result
            )



            # 必须是原字符串子串

            assert result in s, (

                f"\nNot substring!\n"
                f"method={method.__name__}\n"
                f"s={s}\n"
                f"result={result}"

            )



            # 必须回文

            assert is_palindrome(result), (

                f"\nNot palindrome!\n"
                f"{result}"

            )



            # 长度必须正确

            assert len(result)==expected_length, (

                "\nWrong length!\n"
                f"method={method.__name__}\n"
                f"s={s}\n"
                f"expected={expected_length}\n"
                f"got={len(result)}"

            )


    print("\nFixed tests passed!")



    # ==============================
    # 随机测试
    # ==============================

    import random
    import string



    for _ in range(200):


        length = random.randint(1,12)


        s = ''.join(
            random.choice(
                "abc123"
            )
            for _ in range(length)
        )


        expected_length = brute_force_length(s)



        results = [

            method(s)

            for method in methods

        ]



        for result in results:


            assert len(result)==expected_length, (

                "\nRandom test failed\n"
                f"s={s}\n"
                f"result={result}\n"
                f"expected length={expected_length}"

            )



            assert is_palindrome(result)



    print("Random tests passed!")

    print("\nAll tests passed!")



# ==============================
# 运行
# ==============================

if __name__ == "__main__":

    test_longest_palindrome()