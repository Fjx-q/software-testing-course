# email_service.py
class EmailService:
    def send_confirmation_email(self, user_email, amount, payment_id):
        """
        发送支付确认邮件（实际实现可能调用外部API）
        :param user_email: 用户邮箱
        :param amount: 支付金额
        :param payment_id: 支付ID
        :return: 发送成功返回True，失败返回False
        """
        # 这里模拟实际会调用SMTP服务器或第三方邮件服务
        print(f"发送邮件给 {user_email}: 支付金额 ${amount}, 订单号 {payment_id}")
        # 模拟可能出现的失败情况
        if "invalid" in user_email:
            return False
        return True  # 假设大多数情况成功