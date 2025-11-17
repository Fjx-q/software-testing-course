# src/app/auth.py

from typing import Dict

# 伪“数据库”
USER_DB: Dict[str, str] = {
    "alice": "Alice@1234",
    "bob":   "Bob@2024!"
}
# src/app/auth.py

def is_valid_password(pwd: str) -> bool:
    if pwd is None:
        return False
    # 密码长度必须在 8 到 20 之间
    if len(pwd) < 8 or len(pwd) > 20:
        return False
    # 密码不能包含空格
    if any(c.isspace() for c in pwd):
        return False
    # 密码复杂度检查：至少一个大写字母、一个小写字母、一个数字、一个特殊字符
    has_upper = any(c.isupper() for c in pwd)
    has_lower = any(c.islower() for c in pwd)
    has_digit = any(c.isdigit() for c in pwd)
    specials = set("@!#$%^&*._-")
    has_special = any(c in specials for c in pwd)

    return has_upper and has_lower and has_digit and has_special


def login(username: str, password: str) -> bool:
    """
    简化版登录逻辑：
    - 用户存在 & 密码正确
    - 密码需满足复杂度（避免弱口令）
    """
    if not username or not password:
        return False
    if username not in USER_DB:
        return False
    if not is_valid_password(password):
        return False
    return USER_DB[username] == password
