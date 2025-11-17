# test_payment_with_mock.py
import unittest
from unittest.mock import Mock, patch, MagicMock
from payment_service import PaymentService
from email_service import EmailService

class TestPaymentServiceWithMock(unittest.TestCase):
    """
    使用Mock对象测试支付服务
    """
    
    def setUp(self):
        """每个测试前的准备工作"""
        # 创建Mock邮件服务
        self.mock_email_service = Mock(spec=EmailService)
        
        # 创建支付服务并注入Mock
        self.payment_service = PaymentService(self.mock_email_service)
    
    def test_process_payment_success(self):
        """测试支付成功且邮件发送成功的情况"""
        print("\n=== 测试支付成功场景 ===")
        
        # 设置Mock行为
        self.mock_email_service.send_confirmation_email.return_value = True
        
        # 执行测试
        result = self.payment_service.process_payment("user@example.com", 100.0)
        
        # 验证结果
        self.assertEqual(result["amount"], 100.0)
        self.assertTrue(result["email_sent"])
        self.assertEqual(result["status"], "completed")
        self.assertIn("PAY-", result["payment_id"])
        
        # 验证Mock方法被正确调用
        self.mock_email_service.send_confirmation_email.assert_called_once()
        
        # 验证调用参数
        call_args = self.mock_email_service.send_confirmation_email.call_args
        self.assertEqual(call_args[0][0], "user@example.com")  # 第一个参数是邮箱
        self.assertEqual(call_args[0][1], 100.0)              # 第二个参数是金额
        self.assertIn("PAY-", call_args[0][2])                # 第三个参数是支付ID
        
        print(f"支付成功: {result}")
    
    def test_process_payment_email_failure(self):
        """测试支付成功但邮件发送失败的情况"""
        print("\n=== 测试邮件发送失败场景 ===")
        
        # 设置Mock行为 - 邮件发送失败
        self.mock_email_service.send_confirmation_email.return_value = False
        
        result = self.payment_service.process_payment("user@example.com", 50.0)
        
        self.assertEqual(result["amount"], 50.0)
        self.assertFalse(result["email_sent"])
        self.assertEqual(result["status"], "pending_email")
        
        print(f"支付完成但邮件失败: {result}")
    
    def test_process_payment_invalid_amount(self):
        """测试无效金额的支付"""
        print("\n=== 测试无效金额场景 ===")
        
        with self.assertRaises(ValueError) as context:
            self.payment_service.process_payment("user@example.com", -10.0)
        
        self.assertEqual(str(context.exception), "支付金额必须大于0")
        
        # 验证邮件服务没有被调用（因为支付验证失败）
        self.mock_email_service.send_confirmation_email.assert_not_called()
        
        print("无效金额验证成功")
    
    def test_process_payment_invalid_email(self):
        """测试无效邮箱格式"""
        print("\n=== 测试无效邮箱场景 ===")
        
        with self.assertRaises(ValueError) as context:
            self.payment_service.process_payment("invalid-email", 100.0)
        
        self.assertIn("邮箱格式无效", str(context.exception))
        self.mock_email_service.send_confirmation_email.assert_not_called()
        
        print("无效邮箱验证成功")
    
    def test_process_refund_success(self):
        """测试退款成功"""
        print("\n=== 测试退款场景 ===")
        
        self.mock_email_service.send_confirmation_email.return_value = True
        
        result = self.payment_service.process_refund(
            "PAY-1234", "user@example.com", 50.0
        )
        
        self.assertEqual(result["amount"], 50.0)
        self.assertTrue(result["email_sent"])
        self.assertIn("REF-", result["refund_id"])
        
        # 验证退款邮件参数
        call_args = self.mock_email_service.send_confirmation_email.call_args
        self.assertEqual(call_args[0][1], -50.0)  # 退款金额为负
        
        print(f"退款成功: {result}")
        
    def test_mock_call_count_and_times(self):
        """测试Mock调用次数和时机"""
        print("\n=== 测试Mock调用统计 ===")
        
        self.mock_email_service.send_confirmation_email.return_value = True
        
        # 多次调用
        result1 = self.payment_service.process_payment("user1@example.com", 100.0)
        result2 = self.payment_service.process_payment("user2@example.com", 200.0)
        
        # 验证调用次数
        self.assertEqual(self.mock_email_service.send_confirmation_email.call_count, 2)
        
        # 验证每次调用的参数
        calls = self.mock_email_service.send_confirmation_email.call_args_list
        self.assertEqual(calls[0][0][0], "user1@example.com")
        self.assertEqual(calls[1][0][0], "user2@example.com")
        
        print(f"调用次数验证: {self.mock_email_service.send_confirmation_email.call_count}次")
    
    def test_mock_side_effect_exception(self):
        """测试Mock抛出异常的情况"""
        print("\n=== 测试Mock异常处理 ===")
        
        # 设置Mock抛出异常
        self.mock_email_service.send_confirmation_email.side_effect = Exception("SMTP连接失败")
        
        result = self.payment_service.process_payment("user@example.com", 100.0)
        
        # 验证异常被捕获并处理
        self.assertFalse(result["email_sent"])
        self.assertEqual(result["status"], "pending_email")
        
        print(f"异常处理成功: {result}")


class TestAdvancedMockFeatures(unittest.TestCase):
    """测试高级Mock功能"""
    
    def test_magic_mock_usage(self):
        """测试MagicMock的使用"""
        print("\n=== 测试MagicMock ===")
        
        # 使用MagicMock（更强大的Mock）
        magic_mock = MagicMock(spec=EmailService)
        magic_mock.send_confirmation_email.return_value = True
        
        payment_service = PaymentService(magic_mock)
        result = payment_service.process_payment("user@example.com", 100.0)
        
        self.assertTrue(result["email_sent"])
        print("MagicMock测试成功")
    
    def test_mock_with_different_return_values(self):
        """测试Mock返回不同值"""
        print("\n=== 测试Mock多返回值 ===")
        
        mock_service = Mock(spec=EmailService)
        
        # 设置多次调用返回不同值
        mock_service.send_confirmation_email.side_effect = [True, False, True]
        
        payment_service = PaymentService(mock_service)
        
        # 第一次调用
        result1 = payment_service.process_payment("user1@example.com", 100.0)
        self.assertTrue(result1["email_sent"])
        
        # 第二次调用
        result2 = payment_service.process_payment("user2@example.com", 200.0)
        self.assertFalse(result2["email_sent"])
        
        # 第三次调用
        result3 = payment_service.process_payment("user3@example.com", 300.0)
        self.assertTrue(result3["email_sent"])
        
        print("多返回值测试成功")


def print_mock_testing_strategy():
    """打印Mock测试策略说明"""
    print("=" * 60)
    print("              Mock对象测试策略说明")
    print("=" * 60)
    
    print("\n1. Mock的使用场景:")
    print("   - 外部依赖（邮件服务、API调用、数据库）")
    print("   - 复杂或不可控的对象")
    print("   - 测试异常情况和边界条件")
    
    print("\n2. Mock测试验证点:")
    print("   - 方法是否被调用")
    print("   - 调用参数是否正确")
    print("   - 调用次数是否符合预期")
    print("   - 返回值是否正确处理")
    
    print("\n3. Mock配置方法:")
    print("   - return_value: 设置固定返回值")
    print("   - side_effect: 设置副作用（异常、序列返回值）")
    print("   - spec: 限制Mock对象的接口")
    
    print("\n4. 断言方法:")
    print("   - assert_called_once(): 验证调用一次")
    print("   - assert_called_with(): 验证调用参数")
    print("   - assert_not_called(): 验证未调用")
    print("   - call_count: 验证调用次数")
    print("=" * 60)


if __name__ == '__main__':
    # 打印测试策略
    print_mock_testing_strategy()
    
    # 运行测试
    unittest.main(verbosity=2)