import unittest


# ================= 你的原始代码部分 =================
class Solution(object):
    def findSubstring(self, s, words):
        if not s or not words:
            return []

        counts = {}
        for word in words:
            if word in counts:
                counts[word] += 1
            else:
                counts[word] = 1

        result = []
        n, numOfWords, fixLen = len(s), len(words), len(words[0])

        for index in range(0, n - numOfWords * fixLen + 1):
            seen = {}

            index_j = 0
            while index_j < numOfWords:
                word = s[index + index_j * fixLen : index + (index_j + 1) * fixLen]
                if word in counts:
                    if word in seen:
                        seen[word] += 1
                    else:
                        seen[word] = 1

                    if seen[word] > counts[word]:
                        break
                else:
                    break
                index_j += 1

            if index_j == numOfWords:
                result.append(index)

        return result


# ================================================


# ================= 测试代码部分 =================
class TestFindSubstring(unittest.TestCase):
    def setUp(self):
        self.solution = Solution()

    def test_example_1(self):
        """测试题目中的示例 1"""
        s = "barfoothefoobarman"
        words = ["foo", "bar"]
        expected = [0, 9]
        self.assertEqual(
            sorted(self.solution.findSubstring(s, words)), sorted(expected)
        )

    def test_example_2(self):
        """测试题目中的示例 2 (包含重复单词且无法匹配的情况)"""
        s = "wordgoodgoodgoodbestword"
        words = ["word", "good", "best", "word"]
        expected = []
        self.assertEqual(self.solution.findSubstring(s, words), expected)

    def test_example_3(self):
        """测试题目中的示例 3 (连续匹配的情况)"""
        s = "barfoofoobarthefoobarman"
        words = ["bar", "foo", "the"]
        expected = [6, 9, 12]
        self.assertEqual(
            sorted(self.solution.findSubstring(s, words)), sorted(expected)
        )

    def test_empty_inputs(self):
        """测试空输入边界条件"""
        self.assertEqual(self.solution.findSubstring("", ["a"]), [])
        self.assertEqual(self.solution.findSubstring("abc", []), [])

    def test_single_word(self):
        """测试 words 中只有一个单词的情况"""
        s = "abcdef"
        words = ["cd"]
        expected = [2]
        self.assertEqual(self.solution.findSubstring(s, words), expected)

    def test_word_not_in_string(self):
        """测试 words 中的单词在 s 中根本不存在的情况"""
        s = "abcdef"
        words = ["xyz"]
        expected = []
        self.assertEqual(self.solution.findSubstring(s, words), expected)

    def test_string_too_short(self):
        """测试字符串长度小于拼接总长度的情况"""
        s = "ab"
        words = ["abc", "def"]
        expected = []
        self.assertEqual(self.solution.findSubstring(s, words), expected)


if __name__ == "__main__":
    unittest.main(verbosity=2)
