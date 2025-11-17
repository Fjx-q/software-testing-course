# payment_service.py
class PaymentService:
    def __init__(self, email_service):
        """
        初始化支付服务
        :param email_service: 邮件服务实例
        """
        self.email_service = email_service
    
    def process_payment(self, user_email, amount):
        """
        处理支付并发送确认邮件
        :param user_email: 用户邮箱
        :param amount: 支付金额
        :return: 支付结果字典
        :raises ValueError: 金额无效时抛出异常
        """
        # 输入验证
        if amount <= 0:
            raise ValueError("支付金额必须大于0")
        
        if not isinstance(user_email, str) or "@" not in user_email:
            raise ValueError("邮箱格式无效")
        
        # 模拟支付处理逻辑（这里简化处理）
        payment_id = f"PAY-{hash(user_email + str(amount)) % 10000:04d}"
        
        # 发送确认邮件
        try:
            email_sent = self.email_service.send_confirmation_email(
                user_email, 
                amount, 
                payment_id
            )
        except Exception as e:
            email_sent = False
            print(f"邮件发送失败: {e}")
        
        return {
            "payment_id": payment_id,
            "amount": amount,
            "email_sent": email_sent,
            "status": "completed" if email_sent else "pending_email"
        }
    
    def process_refund(self, payment_id, user_email, amount):
        """
        处理退款并发送通知邮件
        """
        if amount <= 0:
            raise ValueError("退款金额必须大于0")
        
        refund_id = f"REF-{hash(payment_id + str(amount)) % 10000:04d}"
        
        # 发送退款通知邮件
        email_sent = self.email_service.send_confirmation_email(
            user_email, 
            -amount,  # 负数表示退款
            refund_id
        )
        
        return {
            "refund_id": refund_id,
            "original_payment_id": payment_id,
            "amount": amount,
            "email_sent": email_sent
        }