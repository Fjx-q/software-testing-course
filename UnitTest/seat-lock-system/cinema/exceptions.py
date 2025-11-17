class SeatLockError(Exception):
    """座位锁定基础异常"""
    pass

class SeatAlreadyLockedError(SeatLockError):
    """座位已被锁定异常"""
    pass

class SeatNotLockedError(SeatLockError):
    """座位未被锁定异常"""
    pass

class LockTimeoutError(SeatLockError):
    """锁定超时异常"""
    pass

class InvalidUserError(SeatLockError):
    """无效用户异常"""
    pass