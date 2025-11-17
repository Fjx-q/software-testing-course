# string_utils.py

def reverse_string(s):
    """
    反转字符串
    :param s: 输入字符串
    :return: 反转后的字符串
    :raises TypeError: 如果输入不是字符串
    """
    if not isinstance(s, str):
        raise TypeError("输入必须为字符串")
    return s[::-1]

def is_palindrome(s):
    """
    检查是否为回文字符串（忽略大小写和空格）
    :param s: 输入字符串
    :return: 如果是回文返回True，否则False
    :raises TypeError: 如果输入不是字符串
    """
    if not isinstance(s, str):
        raise TypeError("输入必须为字符串")
    # 转换为小写并移除空格
    s_clean = s.lower().replace(" ", "")
    return s_clean == s_clean[::-1]

def count_vowels(s):
    """
    统计字符串中的元音字母数量（a,e,i,o,u）
    :param s: 输入字符串
    :return: 元音字母数量
    :raises TypeError: 如果输入不是字符串
    """
    if not isinstance(s, str):
        raise TypeError("输入必须为字符串")
    vowels = "aeiouAEIOU"
    return sum(1 for char in s if char in vowels)

def capitalize_words(s):
    """
    将字符串中每个单词的首字母大写，同时保留原始空格
    :param s: 输入字符串
    :return: 每个单词首字母大写的字符串
    :raises TypeError: 如果输入不是字符串
    """
    if not isinstance(s, str):
        raise TypeError("输入必须为字符串")
    
    # 使用正则表达式来分割单词，但保留空格
    import re
    words = re.split(r'(\s+)', s)  # 按空白字符分割，但保留分隔符
    
    result = []
    for word in words:
        if word.strip():  # 如果是非空单词（不是纯空格）
            result.append(word.capitalize())
        else:
            result.append(word)  # 保留原始的空格
    
    return ''.join(result)

def remove_whitespace(s):
    """
    移除字符串中的所有空白字符
    :param s: 输入字符串
    :return: 移除空白后的字符串
    :raises TypeError: 如果输入不是字符串
    """
    if not isinstance(s, str):
        raise TypeError("输入必须为字符串")
    return ''.join(s.split())

def string_length(s):
    """
    计算字符串长度
    :param s: 输入字符串
    :return: 字符串长度
    :raises TypeError: 如果输入不是字符串
    """
    if not isinstance(s, str):
        raise TypeError("输入必须为字符串")
    return len(s)