# test_string_utils.py
import unittest
import sys
import os

# 添加当前目录到Python路径，确保可以导入string_utils
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from string_utils import reverse_string, is_palindrome, count_vowels, capitalize_words, remove_whitespace, string_length

class TestStringUtils(unittest.TestCase):
    """
    字符串工具函数的单元测试类
    """

    def test_reverse_string(self):
        """测试字符串反转功能"""
        # 正常情况测试
        self.assertEqual(reverse_string("hello"), "olleh")
        self.assertEqual(reverse_string("Python"), "nohtyP")
        self.assertEqual(reverse_string("12345"), "54321")
        
        # 边界情况测试
        self.assertEqual(reverse_string(""), "")  # 空字符串
        self.assertEqual(reverse_string("a"), "a")  # 单字符
        
        # 包含空格和特殊字符
        self.assertEqual(reverse_string("hello world"), "dlrow olleh")
        self.assertEqual(reverse_string("!@#$"), "$#@!")

    def test_reverse_string_invalid_input(self):
        """测试字符串反转的无效输入"""
        with self.assertRaises(TypeError):
            reverse_string(123)  # 数字输入
        with self.assertRaises(TypeError):
            reverse_string(None)  # None输入
        with self.assertRaises(TypeError):
            reverse_string([])  # 列表输入

    def test_is_palindrome(self):
        """测试回文字符串判断"""
        # 是回文的情况
        self.assertTrue(is_palindrome("radar"))
        self.assertTrue(is_palindrome("A man a plan a canal Panama"))
        self.assertTrue(is_palindrome("racecar"))
        self.assertTrue(is_palindrome(""))  # 空字符串是回文
        self.assertTrue(is_palindrome("a"))  # 单字符是回文
        self.assertTrue(is_palindrome("12321"))  # 数字回文
        
        # 不是回文的情况
        self.assertFalse(is_palindrome("hello"))
        self.assertFalse(is_palindrome("Python"))
        self.assertFalse(is_palindrome("12345"))

    def test_count_vowels(self):
        """测试元音字母计数"""
        # 正常情况
        self.assertEqual(count_vowels("hello"), 2)
        self.assertEqual(count_vowels("PYTHON"), 1)
        self.assertEqual(count_vowels("AEIOUaeiou"), 10)
        
        # 边界情况
        self.assertEqual(count_vowels(""), 0)  # 空字符串
        self.assertEqual(count_vowels("bcdfg"), 0)  # 没有元音
        self.assertEqual(count_vowels("123!@#"), 0)  # 只有数字和符号
        
        # 混合情况
        self.assertEqual(count_vowels("Hello World!"), 3)

    def test_capitalize_words(self):
        """测试单词首字母大写"""
        # 正常情况
        self.assertEqual(capitalize_words("hello world"), "Hello World")
        self.assertEqual(capitalize_words("java and python"), "Java And Python")
        self.assertEqual(capitalize_words("multiple   spaces"), "Multiple   Spaces")
        
        # 边界情况
        self.assertEqual(capitalize_words(""), "")  # 空字符串
        self.assertEqual(capitalize_words("a"), "A")  # 单字符
        self.assertEqual(capitalize_words("ALREADY CAPS"), "Already Caps")  # 全大写
        
        # 特殊字符
        self.assertEqual(capitalize_words("hello-world"), "Hello-world")  # 连字符

    def test_remove_whitespace(self):
        """测试移除空白字符"""
        self.assertEqual(remove_whitespace("hello world"), "helloworld")
        self.assertEqual(remove_whitespace("  multiple   spaces  "), "multiplespaces")
        self.assertEqual(remove_whitespace(""), "")
        self.assertEqual(remove_whitespace("   "), "")
        self.assertEqual(remove_whitespace("no_spaces"), "no_spaces")

    def test_string_length(self):
        """测试字符串长度计算"""
        self.assertEqual(string_length("hello"), 5)
        self.assertEqual(string_length(""), 0)
        self.assertEqual(string_length(" "), 1)
        self.assertEqual(string_length("hello world"), 11)

    def test_string_length_invalid_input(self):
        """测试字符串长度的无效输入"""
        with self.assertRaises(TypeError):
            string_length(123)
        with self.assertRaises(TypeError):
            string_length([1, 2, 3])

    def test_integration_multiple_operations(self):
        """测试多个函数的集成使用"""
        test_string = "Hello World"
        
        # 链式操作测试
        reversed_str = reverse_string(test_string)
        vowel_count = count_vowels(test_string)
        capitalized = capitalize_words(test_string)
        
        self.assertEqual(reversed_str, "dlroW olleH")
        self.assertEqual(vowel_count, 3)
        self.assertEqual(capitalized, "Hello World")

if __name__ == '__main__':
    # 运行所有测试
    unittest.main(verbosity=2)