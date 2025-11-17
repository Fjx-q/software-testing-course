# test_borrow.py
import pytest
from library import borrow_book


def test_borrow_success_stock_decrease():
    """
    用例1：正常借书
    - 用户存在
    - 图书存在且库存 > 0
    预期：不抛异常，库存减 1
    """
    users = {"alice"}
    books = {"Python编程": 2}

    borrow_book("alice", "Python编程", users_db=users, books_db=books)

    assert books["Python编程"] == 1  # 库存减少 1


def test_borrow_user_not_exists():
    """
    用例2：用户不存在
    预期：抛出 ValueError，提示“用户不存在”
    """
    users = {"alice"}
    books = {"Python编程": 2}

    with pytest.raises(ValueError, match="用户不存在"):
        borrow_book("bob", "Python编程", users_db=users, books_db=books)


def test_borrow_book_not_exists():
    """
    用例3：图书不存在
    预期：抛出 ValueError，提示“图书不存在”
    """
    users = {"alice"}
    books = {"Python编程": 2}

    with pytest.raises(ValueError, match="图书不存在"):
        borrow_book("alice", "Java编程", users_db=users, books_db=books)


def test_borrow_stock_zero():
    """
    用例4：库存为 0
    预期：抛出 ValueError，提示库存为 0
    """
    users = {"alice"}
    books = {"Python编程": 0}

    with pytest.raises(ValueError, match="库存为 0"):
        borrow_book("alice", "Python编程", users_db=users, books_db=books)


def test_borrow_twice_until_stock_zero():
    """
    用例5：连续借两次，第二次库存为 0
    - 初始库存为 1
    - 第一次借书成功，库存从 1 -> 0
    - 第二次应该抛出“库存为 0”异常
    """
    users = {"alice"}
    books = {"Python编程": 1}

    # 第一次借书成功
    borrow_book("alice", "Python编程", users_db=users, books_db=books)
    assert books["Python编程"] == 0

    # 第二次借书失败
    with pytest.raises(ValueError, match="库存为 0"):
        borrow_book("alice", "Python编程", users_db=users, books_db=books)
