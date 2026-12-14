from typing import List


# ==========================
# 方法1：模拟Z字形移动
# ==========================

def convert(s: str, num_rows: int) -> str:

    if num_rows == 1 or num_rows >= len(s):
        return s

    rows: List[str] = [''] * num_rows

    current_row = 0
    going_down = True

    for char in s:
        rows[current_row] += char

        if current_row == 0:
            going_down = True
        elif current_row == num_rows - 1:
            going_down = False

        if going_down:
            current_row += 1
        else:
            current_row -= 1

    return ''.join(rows)



# ==========================
# 方法2：数学规律
# ==========================

def convert_mathematical(s: str, num_rows: int) -> str:

    if num_rows == 1 or num_rows >= len(s):
        return s

    result = []

    cycle_len = 2 * num_rows - 2

    for row in range(num_rows):

        for i in range(row, len(s), cycle_len):

            result.append(s[i])

            if row != 0 and row != num_rows - 1:

                diagonal_index = i + cycle_len - 2 * row

                if diagonal_index < len(s):
                    result.append(s[diagonal_index])

    return ''.join(result)



# ==========================
# 方法3：优化版
# ==========================

def convert_optimized(s: str, num_rows: int) -> str:

    if not s or num_rows <= 0:
        return ""

    if num_rows == 1:
        return s

    if len(s) <= num_rows:
        return s

    rows: List[List[str]] = [
        [] for _ in range(min(num_rows, len(s)))
    ]

    current_row = 0
    direction = 1

    for char in s:

        rows[current_row].append(char)

        if current_row == 0:
            direction = 1

        elif current_row == num_rows - 1:
            direction = -1

        current_row += direction


    return ''.join(''.join(row) for row in rows)



# ==========================
# 测试函数
# ==========================

def run_test(s, num_rows, expected):

    print("=" * 60)

    print("Input:")
    print("s =", s)
    print("numRows =", num_rows)

    print("\nExpected:")
    print(expected)


    result1 = convert(s, num_rows)
    result2 = convert_mathematical(s, num_rows)
    result3 = convert_optimized(s, num_rows)


    print("\nconvert:")
    print(result1)

    print("convert_mathematical:")
    print(result2)

    print("convert_optimized:")
    print(result3)


    if result1 == expected:
        print("\n✅ convert Passed")
    else:
        print("\n❌ convert Failed")


    if result2 == expected:
        print("✅ convert_mathematical Passed")
    else:
        print("❌ convert_mathematical Failed")


    if result3 == expected:
        print("✅ convert_optimized Passed")
    else:
        print("❌ convert_optimized Failed")



# ==========================
# 测试案例
# ==========================

tests = [

    # Example 1
    (
        "PAYPALISHIRING",
        3,
        "PAHNAPLSIIGYIR"
    ),


    # Example 2
    (
        "PAYPALISHIRING",
        4,
        "PINALSIGYAHRPI"
    ),


    # Example 3
    (
        "A",
        1,
        "A"
    ),


    # numRows 大于字符串长度
    (
        "ABC",
        5,
        "ABC"
    ),


    # numRows=2
    (
        "ABCDEFG",
        2,
        "ACEGBDF"
    ),


    # 较长字符串
    (
        "ABCDEFGHIJKLMNOPQRSTUVWXYZ",
        5,
        "AIQYBHJPRXZCGKOSWD F LTVE".replace(" ","")
    ),


    # 包含特殊字符
    (
        "Hello.World,Test",
        3,
        None
    ),


    # 单字符
    (
        "Z",
        10,
        "Z"
    ),


    # 空字符串测试
    (
        "",
        3,
        ""
    )
]


# ==========================
# 执行测试
# ==========================

for s, rows, expected in tests:

    # 特殊情况自动计算答案
    if expected is None:
        expected = convert(s, rows)

    run_test(
        s,
        rows,
        expected
    )