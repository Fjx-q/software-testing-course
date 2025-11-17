# password_validator.py
def validate_password(password):
    """
    验证密码是否符合要求（等价类划分与边界值分析示例）：
    - 长度6-12位（边界：5,6,7,11,12,13）
    - 必须包含数字和字母（等价类：只有数字、只有字母、混合、特殊字符）
    - 不能包含特殊字符
    """
    if not isinstance(password, str):
        return False, "密码必须为字符串"
    
    # 长度验证（边界值分析）
    if len(password) < 6:
        return False, "密码长度不能少于6位"
    
    if len(password) > 12:
        return False, "密码长度不能超过12位"
    
    # 字符类型验证（等价类划分）
    has_letter = any(char.isalpha() for char in password)
    has_digit = any(char.isdigit() for char in password)
    
    if not has_letter or not has_digit:
        return False, "密码必须包含数字和字母"
    
    # 特殊字符验证
    if not password.isalnum():
        return False, "密码不能包含特殊字符"
    
    return True, "密码验证通过"


def validate_age(age):
    """
    验证年龄（边界值分析示例）：
    - 有效范围：18-60岁
    - 边界值：17,18,19,59,60,61
    """
    if not isinstance(age, int):
        return False, "年龄必须为整数"
    
    if age < 18:
        return False, "年龄不能小于18岁"
    
    if age > 60:
        return False, "年龄不能超过60岁"
    
    return True, "年龄验证通过"