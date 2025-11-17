# tests/unit/test_auth.py

import pytest
from app.auth import is_valid_password,login

# —— 等价类 ——（有效/无效）
@pytest.mark.parametrize("pwd,expected", [
    ("Abcdef1@", True),      # 有效：符合所有条件
    ("Abcdefgh1@", True),    # 有效：符合所有条件
    (None, False),           # 无效：None
    ("", False),             # 无效：空
    ("short1@", False),      # 无效：长度小于 8
    ("long"*6 + "1@", False),# 无效：长度大于 20
    ("abcdefg1@", False),    # 无效：缺少大写字母
    ("ABCDEFG1@", False),    # 无效：缺少小写字母
    ("Abcdefghi@", False),   # 无效：缺少数字
    ("Abcdefghi1", False),   # 无效：缺少特殊字符
    ("Abc def1@", False),    # 无效：包含空格
])
def test_is_valid_password_equivalence(pwd, expected):
    assert is_valid_password(pwd) is expected

# —— 边界值 ——（长度 7、8、20、21）
@pytest.mark.parametrize("pwd,expected", [
    ("Abcde1@", False),             # 7，长度小于 8，应该无效
    ("Abcdef1@", True),             # 8，符合要求，应该有效
    ("Abcdefghijklmno123@", True),  # 20，符合要求，应该有效
    ("Abcdefghijklmnopqr1@", False),# 21，长度大于 20，应该无效
])
def test_is_valid_password_boundaries(pwd, expected):
    assert is_valid_password(pwd) is expected

# —— 登录测试 —— 
def test_login_ok():
    assert login("alice", "Alice@1234") is True

def test_login_invalid_user():
    assert login("nobody", "Alice@1234") is False

def test_login_weak_password_rejected():
    assert login("alice", "alice123") is False
