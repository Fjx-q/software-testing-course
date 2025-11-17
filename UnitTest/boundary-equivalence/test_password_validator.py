# test_password_validator.py
import unittest
from password_validator import validate_password, validate_age

class TestPasswordValidator(unittest.TestCase):
    """
    密码验证器的边界值分析与等价类划分测试
    """
    
    # ==================== 边界值测试 - 长度边界 ====================
    def test_length_boundaries(self):
        """测试密码长度的边界值"""
        print("\n=== 边界值测试：密码长度 ===")
    
         # 下边界分析 (5, 6, 7)
        print("下边界测试：")
        result_5 = validate_password("1234a")  # 5位 - 无效
        print(f"5位密码: {result_5}")
        self.assertFalse(result_5[0])  # 修正：应该是False，不是True
    
        result_6 = validate_password("1234ab")  # 6位 - 有效
        print(f"6位密码: {result_6}")
        self.assertTrue(result_6[0])  # 修正：应该是result_6，不是result_5
    
        result_7 = validate_password("1234abc")  # 7位 - 有效
        print(f"7位密码: {result_7}")
        self.assertTrue(result_7[0])
    
        # 上边界分析 (11, 12, 13)
        print("上边界测试：")
        result_11 = validate_password("1234567890a")    # 11位 - 有效
        print(f"11位密码: {result_11}")
        self.assertTrue(result_11[0])
    
        result_12 = validate_password("1234567890ab")  # 12位 - 有效
        print(f"12位密码: {result_12}")
        self.assertTrue(result_12[0])
    
        result_13 = validate_password("1234567890abc") # 13位 - 无效
        print(f"13位密码: {result_13}")
        self.assertFalse(result_13[0])
    
    # ==================== 等价类测试 - 有效等价类 ====================
    def test_valid_equivalence_classes(self):
        """测试有效等价类"""
        print("\n=== 等价类测试：有效等价类 ===")
        
        valid_passwords = [
            ("abc123", "字母+数字，6位"),      # 有效等价类1
            ("ABC123", "大写字母+数字"),       # 有效等价类2
            ("a1b2c3d4", "混合字母数字，8位"), # 有效等价类3
            ("1234567890ab", "字母+数字，12位") # 有效等价类4
        ]
        
        for pwd, description in valid_passwords:
            with self.subTest(password=pwd, description=description):
                result = validate_password(pwd)
                print(f"{description}: {pwd} -> {result}")
                self.assertTrue(result[0])
    
    # ==================== 等价类测试 - 无效等价类 ====================
    def test_invalid_equivalence_classes(self):
        """测试无效等价类"""
        print("\n=== 等价类测试：无效等价类 ===")
        
        invalid_cases = [
            # (输入, 期望错误消息, 描述)
            ("123456", "密码必须包含数字和字母", "只有数字"),
            ("abcdef", "密码必须包含数字和字母", "只有字母"),
            ("abc123!", "密码不能包含特殊字符", "包含特殊字符"),
            (123456, "密码必须为字符串", "非字符串输入"),
            ("", "密码长度不能少于6位", "空字符串"),
            ("abc12", "密码长度不能少于6位", "5位密码"),
            ("1234567890abc", "密码长度不能超过12位", "13位密码")
        ]
        
        for pwd, expected_error, description in invalid_cases:
            with self.subTest(description=description):
                result = validate_password(pwd)
                print(f"{description}: {pwd} -> {result}")
                self.assertFalse(result[0])
                self.assertIn(expected_error, result[1])
    
    # ==================== 边界值测试 - 年龄验证 ====================
    def test_age_boundaries(self):
        """测试年龄的边界值分析"""
        print("\n=== 边界值测试：年龄验证 ===")
        
        # 年龄边界测试用例
        age_test_cases = [
            (17, False, "17岁-无效（下边界外）"),
            (18, True, "18岁-有效（下边界）"),
            (19, True, "19岁-有效（下边界内）"),
            (59, True, "59岁-有效（上边界内）"),
            (60, True, "60岁-有效（上边界）"),
            (61, False, "61岁-无效（上边界外）")
        ]
        
        for age, expected_valid, description in age_test_cases:
            with self.subTest(description=description):
                result = validate_age(age)
                print(f"{description}: {age}岁 -> {result}")
                self.assertEqual(result[0], expected_valid)


class TestEquivalencePartitioning(unittest.TestCase):
    """
    等价类划分的理论验证测试
    """
    
    def test_equivalence_partitioning_principles(self):
        """验证等价类划分的基本原则"""
        print("\n=== 等价类划分原则验证 ===")
        
        # 原则1：同一等价类中的测试用例应该具有相同的行为
        same_class_passwords = ["abc123", "XYZ789", "test12"]
        for pwd in same_class_passwords:
            result = validate_password(pwd)
            self.assertTrue(result[0], f"相同等价类测试失败: {pwd}")
            print(f"同一等价类验证: {pwd} -> {result}")
        
        # 原则2：不同等价类应该有不同的行为
        different_classes = [
            ("123456", False),  # 只有数字
            ("abcdef", False),  # 只有字母  
            ("abc123", True),   # 数字+字母
            ("abc12!", False)   # 包含特殊字符
        ]
        
        for pwd, expected in different_classes:
            result = validate_password(pwd)
            self.assertEqual(result[0], expected, 
                           f"不同等价类行为不一致: {pwd}")
            print(f"不同等价类验证: {pwd} -> {result} (期望: {expected})")


def print_test_strategy():
    """打印测试策略说明"""
    print("=" * 60)
    print("            边界值分析与等价类划分测试策略")
    print("=" * 60)
    
    print("\n1. 边界值分析策略:")
    print("   - 密码长度: 5,6,7,11,12,13")
    print("   - 年龄范围: 17,18,19,59,60,61")
    
    print("\n2. 等价类划分策略:")
    print("   - 有效等价类:")
    print("     * 6-12位数字+字母组合")
    print("   - 无效等价类:")
    print("     * 长度过短(<6)")
    print("     * 长度过长(>12)") 
    print("     * 只有数字")
    print("     * 只有字母")
    print("     * 包含特殊字符")
    print("     * 非字符串输入")
    
    print("\n3. 测试设计原则:")
    print("   - 每个等价类至少一个测试用例")
    print("   - 边界值及其邻域都要测试")
    print("   - 无效等价类要验证错误消息")
    print("=" * 60)


if __name__ == '__main__':
    # 打印测试策略
    print_test_strategy()
    
    # 运行测试
    unittest.main(verbosity=2)