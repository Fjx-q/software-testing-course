# bank.py

class BankAccount:
    """
    银行账户类
    """
    def __init__(self, account_id, account_holder, balance=0.0):
        """
        初始化银行账户
        :param account_id: 账户ID
        :param account_holder: 账户持有人
        :param balance: 初始余额
        """
        self.account_id = account_id
        self.account_holder = account_holder
        self.balance = balance
    
    def __repr__(self):
        return f"BankAccount({self.account_id}, {self.account_holder}, balance={self.balance})"
    
    def to_dict(self):
        """转换为字典格式，便于测试"""
        return {
            "account_id": self.account_id,
            "account_holder": self.account_holder,
            "balance": self.balance
        }


class BankSystem:
    """
    银行系统类，管理账户和转账
    """
    def __init__(self):
        self.accounts = {}
    
    def create_account(self, account_id, account_holder, initial_balance=0.0):
        """
        创建新账户
        """
        if account_id in self.accounts:
            raise ValueError(f"账户ID {account_id} 已存在")
        
        if initial_balance < 0:
            raise ValueError("初始余额不能为负数")
        
        account = BankAccount(account_id, account_holder, initial_balance)
        self.accounts[account_id] = account
        return account
    
    def get_account(self, account_id):
        """
        根据账户ID获取账户
        """
        if account_id not in self.accounts:
            raise ValueError(f"账户 {account_id} 不存在")
        return self.accounts[account_id]
    
    def transfer(self, from_account_id, to_account_id, amount):
        """
        执行转账操作
        :param from_account_id: 转出账户ID
        :param to_account_id: 转入账户ID
        :param amount: 转账金额
        :return: 转账结果字典
        :raises: 各种业务异常
        """
        # 参数验证
        if amount <= 0:
            raise ValueError("转账金额必须为正数")
        
        if from_account_id == to_account_id:
            raise ValueError("不能向同一账户转账")
        
        # 获取账户
        from_account = self.get_account(from_account_id)
        to_account = self.get_account(to_account_id)
        
        # 检查余额
        if from_account.balance < amount:
            raise ValueError("余额不足")
        
        # 执行转账
        from_account.balance -= amount
        to_account.balance += amount
        
        # 返回转账结果
        return {
            "transaction_id": f"TXN-{hash(f'{from_account_id}{to_account_id}{amount}') % 10000:04d}",
            "from_account": from_account_id,
            "to_account": to_account_id,
            "amount": amount,
            "new_balance_from": from_account.balance,
            "new_balance_to": to_account.balance,
            "status": "completed"
        }
    
    def get_total_balance(self):
        """获取系统总余额（用于验证资金守恒）"""
        return sum(account.balance for account in self.accounts.values())
    
    def account_exists(self, account_id):
        """检查账户是否存在"""
        return account_id in self.accounts


# 独立的转账函数（保持与之前作业的兼容性）
def transfer_funds(from_account, to_account, amount):
    """
    独立的转账函数
    :param from_account: 转出账户字典
    :param to_account: 转入账户字典  
    :param amount: 转账金额
    :return: 更新后的账户字典
    """
    if amount <= 0:
        raise ValueError("转账金额必须为正数")
    
    if from_account["balance"] < amount:
        raise ValueError("余额不足")
    
    if from_account["account_id"] == to_account["account_id"]:
        raise ValueError("不能向同一账户转账")
    
    # 执行转账
    from_account["balance"] -= amount
    to_account["balance"] += amount
    
    return {
        "from_account": from_account,
        "to_account": to_account,
        "amount": amount
    }