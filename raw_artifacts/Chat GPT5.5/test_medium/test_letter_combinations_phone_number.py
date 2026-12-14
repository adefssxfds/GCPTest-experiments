# ==============================
# Solution
# ==============================

class Solution(object):

    def letterCombinations(self, digits):

        phoneMap = {
            '2': 'abc',
            '3': 'def',
            '4': 'ghi',
            '5': 'jkl',
            '6': 'mno',
            '7': 'pqrs',
            '8': 'tuv',
            '9': 'wxyz'
        }


        number = str(digits)


        if number == "":
            return []


        result = ['']


        for char in number:

            values = phoneMap[char]

            new_result = []


            for prefix in result:

                for value in values:

                    new_result.append(
                        prefix + value
                    )


            result = new_result


        return result



# ==============================
# 标准化结果
# ==============================

def normalize(result):

    """
    因为返回顺序不固定，
    所以排序后比较
    """

    return sorted(result)



# ==============================
# 测试代码
# ==============================

def test_letter_combinations():

    solution = Solution()


    test_cases = [

        # Example 1
        {
            "digits": "23",
            "expected": [
                "ad","ae","af",
                "bd","be","bf",
                "cd","ce","cf"
            ]
        },


        # Example 2
        {
            "digits": "2",
            "expected": [
                "a","b","c"
            ]
        },


        # 空字符串
        {
            "digits": "",
            "expected": []
        },


        # 单个数字7
        {
            "digits": "7",
            "expected": [
                "p","q","r","s"
            ]
        },


        # 单个数字9
        {
            "digits": "9",
            "expected": [
                "w","x","y","z"
            ]
        },


        # 两个数字
        {
            "digits": "56",
            "expected": [
                "jm","jn","jo",
                "km","kn","ko",
                "lm","ln","lo"
            ]
        },


        # 三个数字
        {
            "digits": "234",
            "expected": [
                "adg","adh","adi",
                "aeg","aeh","aei",
                "afg","afh","afi",

                "bdg","bdh","bdi",
                "beg","beh","bei",
                "bfg","bfh","bfi",

                "cdg","cdh","cdi",
                "ceg","ceh","cei",
                "cfg","cfh","cfi"
            ]
        }

    ]



    for case in test_cases:


        digits = case["digits"]
        expected = case["expected"]


        result = solution.letterCombinations(
            digits
        )


        result = normalize(result)

        expected = normalize(expected)



        print("======================")
        print("Input:", digits)
        print("Output:", result)
        print("Expected:", expected)



        assert result == expected, (

            "\nTest Failed!\n"
            f"Input: {digits}\n"
            f"Expected: {expected}\n"
            f"Got: {result}"

        )



    print("\nFixed tests passed!")



    # ==============================
    # 随机验证
    # 检查数量是否正确
    # ==============================

    import random


    phone_count = {
        '2':3,
        '3':3,
        '4':3,
        '5':3,
        '6':3,
        '7':4,
        '8':3,
        '9':4
    }


    digits_list = [
        '2','3','4',
        '5','6','7',
        '8','9'
    ]


    for _ in range(100):


        length = random.randint(1,4)


        digits = ''.join(
            random.choice(digits_list)
            for _ in range(length)
        )


        result = solution.letterCombinations(
            digits
        )


        expected_count = 1

        for d in digits:
            expected_count *= phone_count[d]



        assert len(result) == expected_count, (

            "\nRandom test failed!\n"
            f"digits={digits}\n"
            f"expected count={expected_count}\n"
            f"got count={len(result)}"

        )



    print("Random tests passed!")

    print("\nAll test cases passed!")



# ==============================
# 运行测试
# ==============================

if __name__ == "__main__":
    test_letter_combinations()