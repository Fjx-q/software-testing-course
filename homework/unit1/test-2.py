# test_example.py

def add(a, b):
    """一个最简单的被测函数：两个数相加"""
    return a + b


def test_add():
    """测试 add(1, 2) 是否等于 3"""
    result = add(1, 2)
    assert result == 3
