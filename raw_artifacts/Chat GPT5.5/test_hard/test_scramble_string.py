

# ==========================
# Solution
# ==========================

class Solution(object):

    def __init__(self):
        self.cache = {}


    def isScramble(self, s1, s2):

        # 已经判断过
        if (s1, s2) in self.cache:
            return self.cache[(s1, s2)]


        # 完全相同
        if s1 == s2:
            self.cache[(s1, s2)] = True
            return True


        # 长度不同
        if len(s1) != len(s2):
            self.cache[(s1, s2)] = False
            return False


        # 字符组成不同，一定不是scramble
        if sorted(s1) != sorted(s2):

            self.cache[(s1, s2)] = False
            return False



        n = len(s1)


        # 尝试所有切分位置
        for index in range(1, n):


            # 不交换情况
            if (
                self.isScramble(
                    s1[:index],
                    s2[:index]
                )
                and
                self.isScramble(
                    s1[index:],
                    s2[index:]
                )
            ):

                self.cache[(s1, s2)] = True
                return True



            # 交换情况
            if (
                self.isScramble(
                    s1[:index],
                    s2[n-index:]
                )
                and
                self.isScramble(
                    s1[index:],
                    s2[:n-index]
                )
            ):

                self.cache[(s1, s2)] = True
                return True



        self.cache[(s1, s2)] = False

        return False




# ==========================
# 测试代码
# ==========================

def test_isScramble():

    test_cases = [

        # Example 1
        {
            "s1": "great",
            "s2": "rgeat",
            "expected": True
        },


        # Example 2
        {
            "s1": "abcde",
            "s2": "caebd",
            "expected": False
        },


        # Example 3
        {
            "s1": "a",
            "s2": "a",
            "expected": True
        },


        # 相同字符串
        {
            "s1": "abc",
            "s2": "abc",
            "expected": True
        },


        # 简单交换
        {
            "s1": "ab",
            "s2": "ba",
            "expected": True
        },


        # 多层递归交换
        {
            "s1": "abc",
            "s2": "bca",
            "expected": True
        },


        # 字符不同
        {
            "s1": "abc",
            "s2": "abd",
            "expected": False
        },


        # 长字符串
        {
            "s1": "abcdefghijkl",
            "s2": "efghabcdijkl",
            "expected": True
        },


        # 经典失败案例
        {
            "s1": "abcd",
            "s2": "bdac",
            "expected": False
        },


        # 重复字符
        {
            "s1": "aabb",
            "s2": "bbaa",
            "expected": True
        },


        # 重复字符复杂情况
        {
            "s1": "great",
            "s2": "rgtae",
            "expected": True
        }

    ]



    for case in test_cases:


        s1 = case["s1"]

        s2 = case["s2"]

        expected = case["expected"]


        solution = Solution()


        result = solution.isScramble(
            s1,
            s2
        )


        print(
            f"s1={s1}, "
            f"s2={s2}, "
            f"Output={result}, "
            f"Expected={expected}"
        )


        assert result == expected, (

            f"Test failed!\n"
            f"s1={s1}\n"
            f"s2={s2}\n"
            f"Expected={expected}\n"
            f"Got={result}"
        )


    print("\nAll test cases passed!")



# ==========================
# 运行测试
# ==========================

if __name__ == "__main__":

    test_isScramble()