from collections import deque


class Solution(object):

    def removeInvalidParentheses(self, s):

        def is_valid(string):

            count = 0

            for c in string:

                if c == '(':
                    count += 1

                elif c == ')':
                    count -= 1

                    if count < 0:
                        return False

            return count == 0


        result = []

        visited = set()

        queue = deque()

        queue.append(s)

        visited.add(s)

        found = False


        while queue:

            current = queue.popleft()


            if is_valid(current):

                result.append(current)
                found = True


            if found:
                continue


            for i in range(len(current)):

                if current[i] not in "()":
                    continue


                next_string = (
                    current[:i] +
                    current[i+1:]
                )


                if next_string not in visited:

                    visited.add(next_string)
                    queue.append(next_string)


        return result




# ==========================
# 测试辅助函数
# ==========================

def is_valid_parentheses(s):

    count = 0

    for c in s:

        if c == '(':
            count += 1

        elif c == ')':

            count -= 1

            if count < 0:
                return False


    return count == 0



def normalize(result):

    """
    将结果排序，方便比较
    """

    return sorted(result)



# ==========================
# 测试代码
# ==========================

def test_removeInvalidParentheses():

    solution = Solution()


    test_cases = [

        # Example 1
        {
            "input": "()())()",
            "expected": [
                "(())()",
                "()()()"
            ]
        },


        # Example 2
        {
            "input": "(a)())()",
            "expected": [
                "(a())()",
                "(a)()()"
            ]
        },


        # Example 3
        {
            "input": ")(",
            "expected": [
                ""
            ]
        },


        # 已经合法
        {
            "input": "()",
            "expected": [
                "()"
            ]
        },


        # 空字符串
        {
            "input": "",
            "expected": [
                ""
            ]
        },


        # 全部无效右括号
        {
            "input": ")))",
            "expected": [
                ""
            ]
        },


        # 全部无效左括号
        {
            "input": "(((",
            "expected": [
                ""
            ]
        },


        # 含字母
        {
            "input": "a)b(c)d",
            "expected": [
                "ab(c)d"
            ]
        },


        # 多余括号
        {
            "input": "((())",
            "expected": [
                "(())"
            ]
        },


        # 多种删除方案
        {
            "input": "(x))(()",
            "expected": [
                "(x)()",
                "(x())"
            ]
        }

    ]



    for case in test_cases:


        s = case["input"]

        expected = case["expected"]


        result = solution.removeInvalidParentheses(s)



        print(
            f"\nInput: {s}"
        )

        print(
            f"Output: {result}"
        )

        print(
            f"Expected: {expected}"
        )


        # 验证结果数量最小删除
        for item in result:

            assert is_valid_parentheses(item), (
                f"Invalid result: {item}"
            )


        assert normalize(result) == normalize(expected), (

            f"Test failed!\n"
            f"Input: {s}\n"
            f"Expected: {expected}\n"
            f"Got: {result}"
        )


    print("\nAll test cases passed!")



# ==========================
# 运行测试
# ==========================

if __name__ == "__main__":

    test_removeInvalidParentheses()