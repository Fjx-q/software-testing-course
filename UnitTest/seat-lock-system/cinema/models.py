from dataclasses import dataclass
from datetime import datetime, timedelta
from typing import Set

@dataclass
class User:
    user_id: str
    name: str

@dataclass
class Seat:
    seat_id: str
    row: str
    number: int
    is_vip: bool = False

@dataclass
class Show:
    show_id: str
    movie_name: str
    start_time: datetime
    duration: int  # 分钟

@dataclass
class SeatLock:
    lock_id: str
    seat_id: str
    show_id: str
    user_id: str
    locked_at: datetime
    expires_at: datetime
    is_confirmed: bool = False