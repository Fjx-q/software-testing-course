# test_palindrome.py
import pytest
from palindrome import is_palindrome


def test_palindrome_simple_true():
    """简单回文：'aba' 应该返回 True"""
    assert is_palindrome("aba") is True


def test_palindrome_simple_false():
    """非回文：'abc' 应该返回 False"""
    assert is_palindrome("abc") is False


def test_palindrome_ignore_case_and_space():
    """忽略大小写和前后空格"""
    assert is_palindrome("  AbBa  ") is True


def test_palindrome_single_char():
    """单字符字符串视为回文"""
    assert is_palindrome("x") is True


def test_palindrome_non_string_type():
    """非字符串输入应抛出 TypeError"""
    with pytest.raises(TypeError):
        is_palindrome(123)  # type: ignore[arg-type]
