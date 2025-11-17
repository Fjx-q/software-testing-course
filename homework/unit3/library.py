# library.py
"""
简单图书管理系统中的借书功能实现。

要求：
1. 用户是否存在
2. 图书是否可借
3. 借书后库存减少
异常情况：用户不存在、书不存在、库存为 0 均抛出异常（ValueError）
"""

# 简单的“数据库”示例：实际项目里可以来自文件或数据库
DEFAULT_USERS = {"alice", "bob", "charlie"}

DEFAULT_BOOKS = {
    # 书名: 库存数量
    "Python编程": 3,
    "数据结构": 1,
    "操作系统": 0,  # 库存为 0，模拟不可借书
}


def borrow_book(user: str, book: str,
                users_db=None, books_db=None) -> None:
    """
    借书函数：
    - user: 用户名
    - book: 书名
    - users_db / books_db: 可选的用户/图书“数据库”（用于测试时传入自己的数据）

    正常情况：库存减一，不返回内容（或返回 None）
    异常情况：用户不存在 / 图书不存在 / 库存为 0 时抛出 ValueError
    """
    # 如果没有传入自定义“数据库”，就用默认的全局数据
    if users_db is None:
        users_db = DEFAULT_USERS
    if books_db is None:
        books_db = DEFAULT_BOOKS

    # 1. 用户是否存在
    if user not in users_db:
        raise ValueError("用户不存在")

    # 2. 图书是否存在
    if book not in books_db:
        raise ValueError("图书不存在")

    # 3. 图书是否可借（库存 > 0）
    if books_db[book] <= 0:
        raise ValueError("图书库存为 0，无法借阅")

    # 4. 借书后库存减少
    books_db[book] -= 1
    # 可以 return True 表示成功，这里不强制
