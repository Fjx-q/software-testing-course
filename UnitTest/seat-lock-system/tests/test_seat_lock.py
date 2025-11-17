import unittest
from datetime import datetime, timedelta
from unittest.mock import patch, MagicMock
from cinema.seat_lock import CinemaSeatLockSystem
from cinema.models import Seat, Show, User
from cinema.exceptions import *

class TestSeatLockSystem(unittest.TestCase):
    
    def setUp(self):
        """测试前置设置"""
        self.lock_system = CinemaSeatLockSystem(default_lock_timeout=300)
        
        # 创建测试数据
        self.user1 = User("user1", "张三")
        self.user2 = User("user2", "李四")
        
        self.show1 = Show("show1", "复仇者联盟", datetime.now(), 120)
        
        self.seats = [
            Seat("A1", "A", 1),
            Seat("A2", "A", 2),
            Seat("A3", "A", 3),
            Seat("B1", "B", 1, is_vip=True)
        ]
    
    def test_lock_seats_success(self):
        """测试成功锁定座位"""
        print("=== 测试成功锁定座位 ===")
        locks = self.lock_system.lock_seats(
            self.show1.show_id, 
            ["A1", "A2"], 
            self.user1.user_id
        )
        
        self.assertEqual(len(locks), 2)
        self.assertFalse(locks[0].is_confirmed)
        print("座位锁定成功")
    
    def test_lock_already_locked_seat(self):
        """测试锁定已被锁定的座位"""
        print("=== 测试锁定已被锁定的座位 ===")
        # 先锁定座位
        self.lock_system.lock_seats(self.show1.show_id, ["A1"], self.user1.user_id)
        
        # 尝试再次锁定
        with self.assertRaises(SeatAlreadyLockedError):
            self.lock_system.lock_seats(self.show1.show_id, ["A1"], self.user2.user_id)
        print("重复锁定验证成功")
    
    def test_unlock_seats_success(self):
        """测试成功解锁座位"""
        print("=== 测试成功解锁座位 ===")
        # 先锁定座位
        self.lock_system.lock_seats(self.show1.show_id, ["A1", "A2"], self.user1.user_id)
        
        # 解锁座位
        self.lock_system.unlock_seats(self.show1.show_id, ["A1"], self.user1.user_id)
        
        # 验证座位已解锁
        self.assertFalse(self.lock_system.is_seat_locked(self.show1.show_id, "A1"))
        self.assertTrue(self.lock_system.is_seat_locked(self.show1.show_id, "A2"))
        print("座位解锁成功")
    
    def test_unlock_others_seat(self):
        """测试解锁他人锁定的座位"""
        print("=== 测试解锁他人锁定的座位 ===")
        self.lock_system.lock_seats(self.show1.show_id, ["A1"], self.user1.user_id)
        
        with self.assertRaises(InvalidUserError):
            self.lock_system.unlock_seats(self.show1.show_id, ["A1"], self.user2.user_id)
        print("他人座位解锁验证成功")
    
    def test_confirm_lock_success(self):
        """测试确认锁定成功"""
        print("=== 测试确认锁定成功 ===")
        locks = self.lock_system.lock_seats(self.show1.show_id, ["A1"], self.user1.user_id)
        lock_id = locks[0].lock_id
        
        self.lock_system.confirm_lock(lock_id, self.user1.user_id)
        
        # 验证锁定状态
        lock = self.lock_system.locks[lock_id]
        self.assertTrue(lock.is_confirmed)
        print("锁定确认成功")
    
    def test_get_available_seats(self):
        """测试获取可用座位"""
        print("=== 测试获取可用座位 ===")
        # 锁定部分座位
        self.lock_system.lock_seats(self.show1.show_id, ["A1", "A2"], self.user1.user_id)
        
        available_seats = self.lock_system.get_available_seats(self.show1.show_id, self.seats)
        
        available_ids = [seat.seat_id for seat in available_seats]
        self.assertIn("A3", available_ids)
        self.assertIn("B1", available_ids)
        self.assertNotIn("A1", available_ids)
        self.assertNotIn("A2", available_ids)
        
        print(f"可用座位: {available_ids}")
        print("可用座位查询成功")
    
    def test_lock_expiration(self):
        """测试锁定过期"""
        print("=== 测试锁定过期 ===")
        # 创建短期锁定系统
        short_lock_system = CinemaSeatLockSystem(default_lock_timeout=1)  # 1秒超时
        
        short_lock_system.lock_seats(self.show1.show_id, ["A1"], self.user1.user_id)
        
        # 等待超时
        import time
        time.sleep(2)
        
        # 验证座位已自动解锁
        self.assertFalse(short_lock_system.is_seat_locked(self.show1.show_id, "A1"))
        print("锁定过期验证成功")
    
    def test_cleanup_expired_locks(self):
        """测试清理过期锁定"""
        print("=== 测试清理过期锁定 ===")
        # 创建短期锁定
        short_lock_system = CinemaSeatLockSystem(default_lock_timeout=1)
        short_lock_system.lock_seats(self.show1.show_id, ["A1", "A2"], self.user1.user_id)
        
        # 等待超时
        import time
        time.sleep(2)
        
        # 清理过期锁定
        cleaned_count = short_lock_system.cleanup_expired_locks()
        
        self.assertEqual(cleaned_count, 2)
        self.assertEqual(len(short_lock_system.locks), 0)
        print(f"清理了 {cleaned_count} 个过期锁定")
    
    def test_concurrent_seat_booking(self):
        """测试并发座位预订"""
        print("=== 测试并发座位预订 ===")
        # 这个测试在实际并发环境中运行，这里模拟竞态条件
        try:
            # 用户1锁定座位
            self.lock_system.lock_seats(self.show1.show_id, ["A1"], self.user1.user_id)
            
            # 用户2尝试锁定同一座位
            with self.assertRaises(SeatAlreadyLockedError):
                self.lock_system.lock_seats(self.show1.show_id, ["A1"], self.user2.user_id)
            
            print("并发预订竞争处理成功")
        except Exception as e:
            self.fail(f"并发测试失败: {e}")

class TestSeatLockEdgeCases(unittest.TestCase):
    """边界情况测试"""
    
    def setUp(self):
        self.lock_system = CinemaSeatLockSystem()
        self.user = User("user1", "测试用户")
        self.show = Show("show1", "测试电影", datetime.now(), 120)
    
    def test_lock_empty_seat_list(self):
        """测试锁定空座位列表"""
        print("=== 测试锁定空座位列表 ===")
        with self.assertRaises(ValueError):
            self.lock_system.lock_seats(self.show.show_id, [], self.user.user_id)
        print("空座位列表验证成功")
    
    def test_lock_with_invalid_user(self):
        """测试无效用户锁定"""
        print("=== 测试无效用户锁定 ===")
        with self.assertRaises(ValueError):
            self.lock_system.lock_seats(self.show.show_id, ["A1"], "")
        print("无效用户验证成功")
    
    def test_unlock_not_locked_seat(self):
        """测试解锁未锁定的座位"""
        print("=== 测试解锁未锁定的座位 ===")
        with self.assertRaises(SeatNotLockedError):
            self.lock_system.unlock_seats(self.show.show_id, ["A1"], self.user.user_id)
        print("未锁定座位验证成功")

if __name__ == '__main__':
    unittest.main(verbosity=2)