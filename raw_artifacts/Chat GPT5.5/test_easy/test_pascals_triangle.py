from typing import List


# =========================
# 被测试函数
# =========================

def generate(num_rows: int) -> List[List[int]]:

    if num_rows <= 0:

        return []


    triangle = []


    for row_num in range(num_rows):

        row = [0] * (row_num + 1)

        row[0] = row[-1] = 1


        for col in range(1, row_num):

            row[col] = (
                triangle[row_num - 1][col - 1]
                +
                triangle[row_num - 1][col]
            )


        triangle.append(row)


    return triangle



def generate_optimized(num_rows: int) -> List[List[int]]:

    triangle = []


    for i in range(num_rows):

        if i == 0:

            triangle.append([1])

        else:

            prev_row = triangle[i - 1]

            new_row = [1]


            for j in range(1, i):

                new_row.append(
                    prev_row[j - 1]
                    +
                    prev_row[j]
                )


            new_row.append(1)

            triangle.append(new_row)


    return triangle



def generate_mathematical(num_rows: int) -> List[List[int]]:

    triangle = []


    for n in range(num_rows):

        row = []


        for k in range(n + 1):

            if k == 0 or k == n:

                val = 1

            else:

                val = 1


                for i in range(
                    min(k, n-k)
                ):

                    val = (
                        val
                        *
                        (n-i)
                        //
                        (i+1)
                    )


            row.append(val)


        triangle.append(row)


    return triangle



# =========================
# 验证辅助函数
# =========================

def verify_pascal_triangle(
    triangle: List[List[int]]
) -> bool:


    for i, row in enumerate(triangle):


        # 行长度检查

        assert len(row) == i + 1



        # 首尾必须为1

        assert row[0] == 1

        assert row[-1] == 1



        # 对称性

        assert row == row[::-1]



        # 杨辉公式

        if i >= 2:

            for j in range(
                1,
                i
            ):

                assert row[j] == (
                    triangle[i-1][j-1]
                    +
                    triangle[i-1][j]
                )


    return True



# =========================
# 测试代码
# =========================

def test_pascal_triangle():


    test_cases = [

        # Example 1

        (
            5,
            [
                [1],
                [1,1],
                [1,2,1],
                [1,3,3,1],
                [1,4,6,4,1]
            ]
        ),


        # Example 2

        (
            1,
            [
                [1]
            ]
        ),


        # 两行

        (
            2,
            [
                [1],
                [1,1]
            ]
        ),


        # 三行

        (
            3,
            [
                [1],
                [1,1],
                [1,2,1]
            ]
        ),


        # 空输入

        (
            0,
            []
        )

    ]



    methods = [

        generate,

        generate_optimized,

        generate_mathematical

    ]



    for rows, expected in test_cases:


        print(
            "\nTesting rows:",
            rows
        )


        results = []


        for method in methods:


            result = method(rows)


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



        # 三种方法一致

        assert len(
            set(
                tuple(
                    map(
                        tuple,
                        r
                    )
                )
                for r in results
            )
        ) == 1



        verify_pascal_triangle(
            results[0]
        )



    # =========================
    # 最大约束测试
    # =========================

    print(
        "\nTesting numRows=30..."
    )


    for method in methods:


        triangle = method(30)


        print(
            method.__name__,
            "rows:",
            len(triangle)
        )


        assert len(triangle) == 30


        verify_pascal_triangle(
            triangle
        )



    # 验证第30行最后结果

    assert (
        generate(30)[29][15]
        ==
        155117520
    )



    print(
        "\nAll Pascal triangle tests passed!"
    )



# =========================
# 执行测试
# =========================

if __name__ == "__main__":

    test_pascal_triangle()