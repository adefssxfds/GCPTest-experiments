# =========================
# 模拟 API
# =========================

bad_version = None

call_count = 0


def is_bad_version(version: int) -> bool:
    """
    模拟 LeetCode 提供的 API
    """
    global call_count

    call_count += 1

    return version >= bad_version



# =========================
# 被测试函数
# =========================

def first_bad_version(n: int) -> int:

    left, right = 1, n


    while left < right:

        mid = left + (right-left)//2


        if is_bad_version(mid):

            right = mid

        else:

            left = mid + 1


    return left



def first_bad_version_alternative(n: int) -> int:

    left, right = 1, n

    first_bad = n


    while left <= right:

        mid = left+(right-left)//2


        if is_bad_version(mid):

            first_bad = mid

            right = mid-1

        else:

            left = mid+1


    return first_bad



# =========================
# 测试代码
# =========================

def test_first_bad_version():


    global bad_version
    global call_count


    test_cases = [

        # Example 1
        (
            5,
            4
        ),

        # Example 2
        (
            1,
            1
        ),

        # 第一版本坏
        (
            10,
            1
        ),

        # 最后版本坏
        (
            10,
            10
        ),

        # 中间位置
        (
            20,
            13
        ),

        # 大规模测试
        (
            1000000,
            543210
        )

    ]


    methods = [

        first_bad_version,

        first_bad_version_alternative

    ]


    for n, bad in test_cases:


        print(
            f"\nTesting n={n}, bad={bad}"
        )


        for method in methods:


            bad_version = bad

            call_count = 0


            result = method(n)


            print(
                method.__name__,
                "=>",
                result,
                "API calls:",
                call_count
            )


            # 验证结果
            assert result == bad, (
                f"{method.__name__} failed: "
                f"expected {bad}, got {result}"
            )


            # 验证二分查找复杂度
            # log2(n)+1左右
            import math

            max_calls = math.ceil(
                math.log2(n)
            ) + 2


            assert call_count <= max_calls, (
                f"{method.__name__} "
                "made too many API calls"
            )


    print(
        "\nAll first bad version tests passed!"
    )



# =========================
# 执行测试
# =========================

if __name__ == "__main__":

    test_first_bad_version()