from typing import Dict


# ==========================
# 方法1
# ==========================

def roman_to_int(s: str) -> int:

    roman_values = {
        'I': 1,
        'V': 5,
        'X': 10,
        'L': 50,
        'C': 100,
        'D': 500,
        'M': 1000
    }

    result = 0
    i = 0

    while i < len(s):

        if (
            i + 1 < len(s)
            and roman_values[s[i]] < roman_values[s[i+1]]
        ):

            result += (
                roman_values[s[i+1]]
                -
                roman_values[s[i]]
            )

            i += 2

        else:

            result += roman_values[s[i]]
            i += 1


    return result



# ==========================
# 方法2
# ==========================

def roman_to_int_with_pairs(s: str) -> int:

    single_chars = {
        'I':1,
        'V':5,
        'X':10,
        'L':50,
        'C':100,
        'D':500,
        'M':1000
    }


    subtraction_pairs = {

        'IV':4,
        'IX':9,
        'XL':40,
        'XC':90,
        'CD':400,
        'CM':900
    }


    result = 0
    i = 0


    while i < len(s):

        if (
            i+1 < len(s)
            and s[i:i+2] in subtraction_pairs
        ):

            result += subtraction_pairs[s[i:i+2]]

            i += 2

        else:

            result += single_chars[s[i]]

            i += 1


    return result



# ==========================
# 方法3
# ==========================

def roman_to_int_reverse(s: str) -> int:

    roman_values = {
        'I':1,
        'V':5,
        'X':10,
        'L':50,
        'C':100,
        'D':500,
        'M':1000
    }


    result = 0

    prev_value = 0


    for i in range(len(s)-1,-1,-1):

        current_value = roman_values[s[i]]


        if current_value < prev_value:

            result -= current_value

        else:

            result += current_value


        prev_value = current_value


    return result



# ==========================
# 方法4
# ==========================

def roman_to_int_sum_and_subtract(s: str) -> int:

    roman_values = {
        'I':1,
        'V':5,
        'X':10,
        'L':50,
        'C':100,
        'D':500,
        'M':1000
    }


    total = sum(
        roman_values[c]
        for c in s
    )


    for i in range(len(s)-1):

        if (
            roman_values[s[i]]
            <
            roman_values[s[i+1]]
        ):

            total -= 2 * roman_values[s[i]]


    return total



# ==========================
# 方法5
# ==========================

def roman_to_int_state_machine(s: str) -> int:

    roman_values = {
        'I':1,
        'V':5,
        'X':10,
        'L':50,
        'C':100,
        'D':500,
        'M':1000
    }


    subtraction_rules = {

        'I': {'V','X'},

        'X': {'L','C'},

        'C': {'D','M'}

    }


    result = 0

    prev_char = None


    for char in s:

        current_value = roman_values[char]


        if (
            prev_char
            and prev_char in subtraction_rules
            and char in subtraction_rules[prev_char]
        ):

            result = (
                result
                -
                roman_values[prev_char]
                +
                (
                    current_value
                    -
                    roman_values[prev_char]
                )
            )

        else:

            result += current_value


        prev_char = char


    return result



# ==========================
# 测试函数
# ==========================

def run_test(s, expected):

    functions = [

        roman_to_int,

        roman_to_int_with_pairs,

        roman_to_int_reverse,

        roman_to_int_sum_and_subtract,

        roman_to_int_state_machine

    ]


    print("="*60)

    print("Input:", s)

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
# 测试数据
# ==========================

tests = [

    # Example 1
    (
        "III",
        3
    ),


    # Example 2
    (
        "LVIII",
        58
    ),


    # Example 3
    (
        "MCMXC",
        1994
    ),


    # subtraction cases

    (
        "IV",
        4
    ),

    (
        "IX",
        9
    ),

    (
        "XL",
        40
    ),

    (
        "XC",
        90
    ),

    (
        "CD",
        400
    ),

    (
        "CM",
        900
    ),


    # basic numbers

    (
        "I",
        1
    ),

    (
        "V",
        5
    ),

    (
        "X",
        10
    ),


    # mixed

    (
        "XXVIII",
        28
    ),


    (
        "XLII",
        42
    ),


    (
        "DCCLXXXVIII",
        788
    ),


    # max value

    (
        "MMMCMXCIX",
        3999
    ),


    # repeated symbols

    (
        "MMXXVI",
        2026
    ),


    (
        "CDXLIV",
        444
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