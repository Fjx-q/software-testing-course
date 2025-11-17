# palindrome.py
"""
一个简单的工具函数：判断字符串是否为回文。

回文：忽略大小写，字符串正着读和反着读相同。
"""

def is_palindrome(s: str) -> bool:
    """判断给定字符串 s 是否为回文串。"""
    if not isinstance(s, str):
        raise TypeError("输入必须是字符串")

    # 去掉前后空格，统一小写
    normalized = s.strip().lower()

    # 空串或长度为 1，看作回文
    if len(normalized) <= 1:
        return True

    return normalized == normalized[::-1]
