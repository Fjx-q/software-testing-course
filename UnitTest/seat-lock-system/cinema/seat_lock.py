import uuid
from datetime import datetime, timedelta
from typing import Dict, List, Set, Optional
from .models import Seat, Show, User, SeatLock
from .exceptions import *

class CinemaSeatLockSystem:
    def __init__(self, default_lock_timeout: int = 300):  # 默认5分钟
        self.default_lock_timeout = default_lock_timeout
        self.locks: Dict[str, SeatLock] = {}  # lock_id -> SeatLock
        self.seat_locks: Dict[str, Dict[str, str]] = {}  # show_id -> {seat_id -> lock_id}
        self.user_locks: Dict[str, Set[str]] = {}  # user_id -> set of lock_ids
        
    def lock_seats(self, show_id: str, seat_ids: List[str], user_id: str) -> List[SeatLock]:
        """锁定座位"""
        self._validate_input(show_id, seat_ids, user_id)
        
        # 检查座位是否已被锁定
        for seat_id in seat_ids:
            if self.is_seat_locked(show_id, seat_id):
                raise SeatAlreadyLockedError(f"座位 {seat_id} 已被锁定")
        
        # 创建锁定
        locks = []
        for seat_id in seat_ids:
            lock = self._create_lock(show_id, seat_id, user_id)
            locks.append(lock)
            
        return locks
    
    def unlock_seats(self, show_id: str, seat_ids: List[str], user_id: str) -> None:
        """解锁座位"""
        for seat_id in seat_ids:
            lock_id = self._get_lock_id(show_id, seat_id)
            if not lock_id:
                raise SeatNotLockedError(f"座位 {seat_id} 未被锁定")
            
            lock = self.locks[lock_id]
            if lock.user_id != user_id:
                raise InvalidUserError("只能解锁自己锁定的座位")
            
            self._remove_lock(lock_id, show_id, seat_id, user_id)
    
    def confirm_lock(self, lock_id: str, user_id: str) -> None:
        """确认锁定（支付成功）"""
        if lock_id not in self.locks:
            raise SeatNotLockedError("锁定不存在")
        
        lock = self.locks[lock_id]
        if lock.user_id != user_id:
            raise InvalidUserError("只能确认自己锁定的座位")
        
        lock.is_confirmed = True
    
    def is_seat_locked(self, show_id: str, seat_id: str) -> bool:
        """检查座位是否被锁定"""
        lock_id = self._get_lock_id(show_id, seat_id)
        if not lock_id:
            return False
        
        lock = self.locks[lock_id]
        if datetime.now() > lock.expires_at:
            # 锁定已过期，自动清理
            self._remove_lock(lock_id, show_id, seat_id, lock.user_id)
            return False
        
        return True
    
    def get_available_seats(self, show_id: str, all_seats: List[Seat]) -> List[Seat]:
        """获取可用座位"""
        return [seat for seat in all_seats if not self.is_seat_locked(show_id, seat.seat_id)]
    
    def cleanup_expired_locks(self) -> int:
        """清理过期锁定，返回清理数量"""
        expired_locks = []
        current_time = datetime.now()
        
        for lock_id, lock in self.locks.items():
            if current_time > lock.expires_at and not lock.is_confirmed:
                expired_locks.append(lock_id)
        
        for lock_id in expired_locks:
            lock = self.locks[lock_id]
            self._remove_lock(lock_id, lock.show_id, lock.seat_id, lock.user_id)
        
        return len(expired_locks)
    
    def _create_lock(self, show_id: str, seat_id: str, user_id: str) -> SeatLock:
        """创建锁定记录"""
        lock_id = str(uuid.uuid4())
        locked_at = datetime.now()
        expires_at = locked_at + timedelta(seconds=self.default_lock_timeout)
        
        lock = SeatLock(
            lock_id=lock_id,
            seat_id=seat_id,
            show_id=show_id,
            user_id=user_id,
            locked_at=locked_at,
            expires_at=expires_at
        )
        
        # 存储锁定
        self.locks[lock_id] = lock
        
        # 更新索引
        if show_id not in self.seat_locks:
            self.seat_locks[show_id] = {}
        self.seat_locks[show_id][seat_id] = lock_id
        
        if user_id not in self.user_locks:
            self.user_locks[user_id] = set()
        self.user_locks[user_id].add(lock_id)
        
        return lock
    
    def _get_lock_id(self, show_id: str, seat_id: str) -> Optional[str]:
        """获取座位的锁定ID"""
        return self.seat_locks.get(show_id, {}).get(seat_id)
    
    def _remove_lock(self, lock_id: str, show_id: str, seat_id: str, user_id: str) -> None:
        """移除锁定记录"""
        # 从所有索引中移除
        del self.locks[lock_id]
        
        if show_id in self.seat_locks and seat_id in self.seat_locks[show_id]:
            del self.seat_locks[show_id][seat_id]
        
        if user_id in self.user_locks and lock_id in self.user_locks[user_id]:
            self.user_locks[user_id].remove(lock_id)
            if not self.user_locks[user_id]:
                del self.user_locks[user_id]
    
    def _validate_input(self, show_id: str, seat_ids: List[str], user_id: str) -> None:
        """验证输入参数"""
        if not show_id:
            raise ValueError("场次ID不能为空")
        if not seat_ids:
            raise ValueError("座位列表不能为空")
        if not user_id:
            raise ValueError("用户ID不能为空")