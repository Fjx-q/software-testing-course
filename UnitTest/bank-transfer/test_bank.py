# test_bank.py
import unittest
from bank import BankSystem, BankAccount, transfer_funds

class TestBankSystem(unittest.TestCase):
    """
    银行系统单元测试
    """
    
    def setUp(self):
        """每个测试前的准备工作"""
        self.bank = BankSystem()
        
        # 创建测试账户
        self.account_a = self.bank.create_account("A001", "张三", 1000.0)
        self.account_b = self.bank.create_account("B001", "李四", 500.0)
        self.account_c = self.bank.create_account("C001", "王五", 200.0)
    
    def test_create_account_success(self):
        """测试成功创建账户"""
        print("\n=== 测试创建账户 ===")
        
        account = self.bank.create_account("D001", "赵六", 300.0)
        
        self.assertEqual(account.account_id, "D001")
        self.assertEqual(account.account_holder, "赵六")
        self.assertEqual(account.balance, 300.0)
        self.assertTrue(self.bank.account_exists("D001"))
        
        print(f"账户创建成功: {account}")
    
    def test_create_account_duplicate_id(self):
        """测试创建重复账户ID"""
        print("\n=== 测试重复账户ID ===")
        
        with self.assertRaises(ValueError) as context:
            self.bank.create_account("A001", "其他用户", 100.0)
        
        self.assertIn("已存在", str(context.exception))
        print("重复账户ID验证成功")
    
    def test_create_account_negative_balance(self):
        """测试创建负余额账户"""
        print("\n=== 测试负余额账户 ===")
        
        with self.assertRaises(ValueError) as context:
            self.bank.create_account("E001", "测试用户", -50.0)
        
        self.assertIn("不能为负数", str(context.exception))
        print("负余额验证成功")
    
    def test_transfer_success(self):
        """测试正常转账"""
        print("\n=== 测试正常转账 ===")
        
        initial_total = self.bank.get_total_balance()
        
        result = self.bank.transfer("A001", "B001", 300.0)
        
        # 验证转账结果
        self.assertEqual(result["from_account"], "A001")
        self.assertEqual(result["to_account"], "B001")
        self.assertEqual(result["amount"], 300.0)
        self.assertEqual(result["status"], "completed")
        self.assertIn("TXN-", result["transaction_id"])
        
        # 验证账户余额更新
        self.assertEqual(self.account_a.balance, 700.0)
        self.assertEqual(self.account_b.balance, 800.0)
        
        # 验证资金守恒
        self.assertEqual(self.bank.get_total_balance(), initial_total)
        
        print(f"转账成功: {result}")
        print(f"转账后余额 - {self.account_a.account_holder}: {self.account_a.balance}")
        print(f"转账后余额 - {self.account_b.account_holder}: {self.account_b.balance}")
    
    def test_transfer_insufficient_balance(self):
        """测试余额不足"""
        print("\n=== 测试余额不足 ===")
        
        initial_balance_a = self.account_a.balance
        initial_balance_b = self.account_b.balance
        
        with self.assertRaises(ValueError) as context:
            self.bank.transfer("A001", "B001", 1500.0)
        
        self.assertEqual(str(context.exception), "余额不足")
        
        # 验证余额没有被修改
        self.assertEqual(self.account_a.balance, initial_balance_a)
        self.assertEqual(self.account_b.balance, initial_balance_b)
        
        print("余额不足验证成功")
    
    def test_transfer_negative_amount(self):
        """测试负金额转账"""
        print("\n=== 测试负金额转账 ===")
        
        with self.assertRaises(ValueError) as context:
            self.bank.transfer("A001", "B001", -100.0)
        
        self.assertEqual(str(context.exception), "转账金额必须为正数")
        print("负金额验证成功")
    
    def test_transfer_zero_amount(self):
        """测试零金额转账"""
        print("\n=== 测试零金额转账 ===")
        
        with self.assertRaises(ValueError) as context:
            self.bank.transfer("A001", "B001", 0.0)
        
        self.assertEqual(str(context.exception), "转账金额必须为正数")
        print("零金额验证成功")
    
    def test_transfer_to_same_account(self):
        """测试向同一账户转账"""
        print("\n=== 测试同一账户转账 ===")
        
        with self.assertRaises(ValueError) as context:
            self.bank.transfer("A001", "A001", 100.0)
        
        self.assertEqual(str(context.exception), "不能向同一账户转账")
        print("同一账户转账验证成功")
    
    def test_transfer_nonexistent_account(self):
        """测试向不存在的账户转账"""
        print("\n=== 测试不存在账户转账 ===")
        
        with self.assertRaises(ValueError) as context:
            self.bank.transfer("A001", "X999", 100.0)
        
        self.assertIn("不存在", str(context.exception))
        print("不存在账户验证成功")
    
    def test_transfer_boundary_amount(self):
        """测试边界金额转账（刚好等于余额）"""
        print("\n=== 测试边界金额转账 ===")
        
        result = self.bank.transfer("A001", "B001", 1000.0)
        
        self.assertEqual(self.account_a.balance, 0.0)
        self.assertEqual(self.account_b.balance, 1500.0)
        self.assertEqual(result["amount"], 1000.0)
        
        print(f"边界金额转账成功: {result}")
    
    def test_transfer_small_amount(self):
        """测试小额转账"""
        print("\n=== 测试小额转账 ===")
        
        result = self.bank.transfer("A001", "B001", 0.01)  # 1分钱
        
        self.assertEqual(result["amount"], 0.01)
        self.assertAlmostEqual(self.account_a.balance, 999.99, places=2)
        self.assertAlmostEqual(self.account_b.balance, 500.01, places=2)
        
        print(f"小额转账成功: {result}")
    
    def test_multiple_transfers(self):
        """测试多次连续转账"""
        print("\n=== 测试多次转账 ===")
        
        initial_total = self.bank.get_total_balance()
        
        # 第一次转账
        result1 = self.bank.transfer("A001", "B001", 100.0)
        self.assertEqual(self.account_a.balance, 900.0)
        self.assertEqual(self.account_b.balance, 600.0)
        
        # 第二次转账
        result2 = self.bank.transfer("B001", "C001", 150.0)
        self.assertEqual(self.account_b.balance, 450.0)
        self.assertEqual(self.account_c.balance, 350.0)
        
        # 第三次转账
        result3 = self.bank.transfer("C001", "A001", 50.0)
        self.assertEqual(self.account_c.balance, 300.0)
        self.assertEqual(self.account_a.balance, 950.0)
        
        # 验证资金守恒
        self.assertEqual(self.bank.get_total_balance(), initial_total)
        
        print("多次转账验证成功")
        print(f"最终余额 - 张三: {self.account_a.balance}")
        print(f"最终余额 - 李四: {self.account_b.balance}")
        print(f"最终余额 - 王五: {self.account_c.balance}")


class TestTransferFundsFunction(unittest.TestCase):
    """
    独立转账函数的测试
    """
    
    def setUp(self):
        """测试准备"""
        self.account_x = {"account_id": "X001", "balance": 1000.0}
        self.account_y = {"account_id": "Y001", "balance": 500.0}
    
    def test_transfer_funds_success(self):
        """测试独立转账函数成功"""
        print("\n=== 测试独立转账函数 ===")
        
        result = transfer_funds(self.account_x, self.account_y, 300.0)
        
        self.assertEqual(self.account_x["balance"], 700.0)
        self.assertEqual(self.account_y["balance"], 800.0)
        self.assertEqual(result["amount"], 300.0)
        
        print(f"独立转账成功: {result}")
    
    def test_transfer_funds_insufficient_balance(self):
        """测试独立转账函数余额不足"""
        with self.assertRaises(ValueError) as context:
            transfer_funds(self.account_x, self.account_y, 1500.0)
        
        self.assertEqual(str(context.exception), "余额不足")
    
    def test_transfer_funds_same_account(self):
        """测试独立转账函数同一账户"""
        with self.assertRaises(ValueError) as context:
            transfer_funds(self.account_x, self.account_x, 100.0)
        
        self.assertEqual(str(context.exception), "不能向同一账户转账")


class TestBankAccountClass(unittest.TestCase):
    """
    银行账户类的测试
    """
    
    def test_bank_account_creation(self):
        """测试银行账户创建"""
        account = BankAccount("TEST001", "测试用户", 1000.0)
        
        self.assertEqual(account.account_id, "TEST001")
        self.assertEqual(account.account_holder, "测试用户")
        self.assertEqual(account.balance, 1000.0)
    
    def test_bank_account_repr(self):
        """测试银行账户字符串表示"""
        account = BankAccount("TEST002", "测试用户", 500.0)
        repr_str = repr(account)
        
        self.assertIn("TEST002", repr_str)
        self.assertIn("500.0", repr_str)
    
    def test_bank_account_to_dict(self):
        """测试银行账户转字典"""
        account = BankAccount("TEST003", "测试用户", 750.0)
        account_dict = account.to_dict()
        
        self.assertEqual(account_dict["account_id"], "TEST003")
        self.assertEqual(account_dict["account_holder"], "测试用户")
        self.assertEqual(account_dict["balance"], 750.0)


def print_bank_testing_strategy():
    """打印银行测试策略说明"""
    print("=" * 60)
    print("                 银行转账系统测试策略")
    print("=" * 60)
    
    print("\n1. 正常功能测试:")
    print("   - 成功创建账户")
    print("   - 正常转账操作")
    print("   - 边界金额转账（刚好等于余额）")
    print("   - 小额转账（0.01元）")
    print("   - 多次连续转账")
    
    print("\n2. 异常情况测试:")
    print("   - 余额不足")
    print("   - 负金额转账")
    print("   - 零金额转账")
    print("   - 同一账户转账")
    print("   - 不存在的账户")
    print("   - 重复账户ID")
    print("   - 负余额账户创建")
    
    print("\n3. 业务规则验证:")
    print("   - 资金守恒原则")
    print("   - 账户余额正确更新")
    print("   - 转账状态正确返回")
    print("   - 错误消息准确清晰")
    
    print("\n4. 边界值测试:")
    print("   - 金额边界：0, 0.01, 余额值, 余额+0.01")
    print("   - 账户边界：存在/不存在账户")
    print("   - 余额边界：0余额转账")
    print("=" * 60)


if __name__ == '__main__':
    # 打印测试策略
    print_bank_testing_strategy()
    
    # 运行测试
    unittest.main(verbosity=2)