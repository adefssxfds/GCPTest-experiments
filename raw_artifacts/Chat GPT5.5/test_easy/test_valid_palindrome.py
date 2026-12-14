# ==========================
# 方法1：双指针
# ==========================

def is_palindrome(s: str) -> bool:

    left, right = 0, len(s)-1


    while left < right:


        while left < right and not s[left].isalnum():

            left += 1


        while left < right and not s[right].isalnum():

            right -= 1



        if s[left].lower() != s[right].lower():

            return False


        left += 1

        right -= 1



    return True



# ==========================
# 方法2：预处理
# ==========================

def is_palindrome_preprocessing(s: str) -> bool:

    processed = ''.join(
        char.lower()
        for char in s
        if char.isalnum()
    )


    return processed == processed[::-1]



# ==========================
# 方法3：递归
# ==========================

def is_palindrome_recursive(s: str) -> bool:


    def helper(left, right):


        if left >= right:

            return True



        if not s[left].isalnum():

            return helper(
                left+1,
                right
            )



        if not s[right].isalnum():

            return helper(
                left,
                right-1
            )



        if s[left].lower() != s[right].lower():

            return False



        return helper(
            left+1,
            right-1
        )


    return helper(
        0,
        len(s)-1
    )



# ==========================
# 测试函数
# ==========================

def run_test(s, expected):


    functions = [

        is_palindrome,

        is_palindrome_preprocessing,

        is_palindrome_recursive

    ]


    print("="*60)

    print("Input:")
    print(repr(s))

    print("Expected:", expected)



    for func in functions:


        result = func(s)


        if result == expected:

            print(
                f"✅ {func.__name__}: {result}"
            )

        else:

            print(
                f"❌ {func.__name__}: {result}"
            )



# ==========================
# 测试案例
# ==========================

tests = [


    # Example 1
    (
        "A man, a plan, a canal: Panama",
        True
    ),



    # Example 2
    (
        "race a car",
        False
    ),



    # Example 3
    (
        " ",
        True
    ),



    # 普通回文
    (
        "level",
        True
    ),



    # 非回文
    (
        "hello",
        False
    ),



    # 大小写
    (
        "RaceCar",
        True
    ),



    # 数字回文
    (
        "12321",
        True
    ),



    # 数字非回文
    (
        "12345",
        False
    ),



    # 混合数字和字符
    (
        "A1B2B1A",
        True
    ),



    # 只有特殊字符
    (
        "!!!@@@###",
        True
    ),



    # 空字符串
    (
        "",
        True
    ),



    # 单字符
    (
        "a",
        True
    ),



    # 两字符
    (
        "ab",
        False
    ),



    # 标点干扰
    (
        ".,a.",
        True
    ),



    # 长字符串
    (
        "abccba" * 1000,
        True
    ),



    # 长字符串非回文
    (
        "a" * 10000 + "b",
        False
    )

]



# ==========================
# 执行测试
# ==========================

for s, answer in tests:

    run_test(
        s,
        answer
    )