from typing import List


def convert(s: str, num_rows: int) -> str:
    if num_rows == 1 or num_rows >= len(s):
        return s

    rows: List[str] = [""] * num_rows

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

    return "".join(rows)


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

    return "".join(result)


def convert_optimized(s: str, num_rows: int) -> str:
    if not s or num_rows <= 0:
        return ""
    if num_rows == 1:
        return s
    if len(s) <= num_rows:
        return s
    rows: List[List[str]] = [[] for _ in range(min(num_rows, len(s)))]

    current_row = 0
    direction = 1  # 1 for down, -1 for up

    for char in s:
        rows[current_row].append(char)

        if current_row == 0:
            direction = 1
        elif current_row == num_rows - 1:
            direction = -1

        current_row += direction
    return "".join("".join(row) for row in rows)


def test_zigzag_conversion():
    print("=" * 50)
    print("Zigzag Conversion 测试")
    print("=" * 50)

    # 测试用例1
    s1 = "PAYPALISHIRING"
    num_rows1 = 3
    expected1 = "PAHNAPLSIIGYIR"
    result1a = convert(s1, num_rows1)
    result1b = convert_mathematical(s1, num_rows1)
    result1c = convert_optimized(s1, num_rows1)
    print(f"测试1: s='{s1}', numRows={num_rows1}")
    print(f"  预期结果: {expected1}")
    print(f"  convert(): {result1a} {'✓' if result1a == expected1 else '✗'}")
    print(
        f"  convert_mathematical(): {result1b} {'✓' if result1b == expected1 else '✗'}"
    )
    print(f"  convert_optimized(): {result1c} {'✓' if result1c == expected1 else '✗'}")
    print()

    # 测试用例2
    s2 = "PAYPALISHIRING"
    num_rows2 = 4
    expected2 = "PINALSIGYAHRPI"
    result2a = convert(s2, num_rows2)
    result2b = convert_mathematical(s2, num_rows2)
    result2c = convert_optimized(s2, num_rows2)
    print(f"测试2: s='{s2}', numRows={num_rows2}")
    print(f"  预期结果: {expected2}")
    print(f"  convert(): {result2a} {'✓' if result2a == expected2 else '✗'}")
    print(
        f"  convert_mathematical(): {result2b} {'✓' if result2b == expected2 else '✗'}"
    )
    print(f"  convert_optimized(): {result2c} {'✓' if result2c == expected2 else '✗'}")
    print()

    # 测试用例3
    s3 = "A"
    num_rows3 = 1
    expected3 = "A"
    result3a = convert(s3, num_rows3)
    result3b = convert_mathematical(s3, num_rows3)
    result3c = convert_optimized(s3, num_rows3)
    print(f"测试3: s='{s3}', numRows={num_rows3}")
    print(f"  预期结果: {expected3}")
    print(f"  convert(): {result3a} {'✓' if result3a == expected3 else '✗'}")
    print(
        f"  convert_mathematical(): {result3b} {'✓' if result3b == expected3 else '✗'}"
    )
    print(f"  convert_optimized(): {result3c} {'✓' if result3c == expected3 else '✗'}")
    print()

    # 额外测试用例4: 短字符串，行数大于长度
    s4 = "HELLO"
    num_rows4 = 10
    expected4 = "HELLO"
    result4a = convert(s4, num_rows4)
    result4b = convert_mathematical(s4, num_rows4)
    result4c = convert_optimized(s4, num_rows4)
    print(f"测试4: s='{s4}', numRows={num_rows4}")
    print(f"  预期结果: {expected4}")
    print(f"  convert(): {result4a} {'✓' if result4a == expected4 else '✗'}")
    print(
        f"  convert_mathematical(): {result4b} {'✓' if result4b == expected4 else '✗'}"
    )
    print(f"  convert_optimized(): {result4c} {'✓' if result4c == expected4 else '✗'}")
    print()

    # 额外测试用例5: 两行
    s5 = "ABCDEF"
    num_rows5 = 2
    expected5 = "ACEBDF"  # A C E / B D F
    result5a = convert(s5, num_rows5)
    result5b = convert_mathematical(s5, num_rows5)
    result5c = convert_optimized(s5, num_rows5)
    print(f"测试5: s='{s5}', numRows={num_rows5}")
    print(f"  预期结果: {expected5}")
    print(f"  convert(): {result5a} {'✓' if result5a == expected5 else '✗'}")
    print(
        f"  convert_mathematical(): {result5b} {'✓' if result5b == expected5 else '✗'}"
    )
    print(f"  convert_optimized(): {result5c} {'✓' if result5c == expected5 else '✗'}")
    print()

    # 额外测试用例6: 包含特殊字符
    s6 = "A,B,C.D,E"
    num_rows6 = 3
    expected6 = "A,.C,EBD" if convert(s6, num_rows6) == "A,.C,EBD" else "A,.C,EBD"
    # 手动计算: A . E / , C / B D
    result6a = convert(s6, num_rows6)
    expected6 = "A,.C,EBD"  # 行0: A . E, 行1: , C, 行2: B D -> "A,.C,EBD"
    print(f"测试6: s='{s6}', numRows={num_rows6}")
    print(f"  预期结果: {expected6}")
    print(f"  convert(): {result6a} {'✓' if result6a == expected6 else '✗'}")
    print()

    # 额外测试用例7: 字符串长度1000的测试（性能测试）
    s7 = "A" * 1000
    num_rows7 = 100
    print(f"测试7: 长度1000的字符串, numRows=100")
    print(f"  所有方法都应该能正常处理")
    try:
        result7a = convert(s7, num_rows7)
        result7b = convert_mathematical(s7, num_rows7)
        result7c = convert_optimized(s7, num_rows7)
        print(f"  convert(): 成功 ✓ (结果长度: {len(result7a)})")
        print(f"  convert_mathematical(): 成功 ✓ (结果长度: {len(result7b)})")
        print(f"  convert_optimized(): 成功 ✓ (结果长度: {len(result7c)})")
        print(
            f"  所有结果长度一致: {len(result7a) == len(result7b) == len(result7c) == 1000}"
        )
    except Exception as e:
        print(f"  错误: {e}")
    print()

    print("=" * 50)
    print("测试完成！")
    print("=" * 50)


if __name__ == "__main__":
    test_zigzag_conversion()
