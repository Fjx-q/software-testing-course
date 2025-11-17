import subprocess
import time
import requests
import os
import signal

# 启动 Flask 服务
flask_process = subprocess.Popen(
    ["python", "checkout/app.py"],
    stdout=subprocess.PIPE,
    stderr=subprocess.PIPE,
    creationflags=subprocess.CREATE_NEW_PROCESS_GROUP  # 用于后续中断
)
time.sleep(1)  # 等待服务启动

try:
    base_url = "http://127.0.0.1:5002"

    # 测试1：无优惠券的购物车结算
    cart = {"items": [{"name": "apple", "price": 3.0, "quantity": 4}]}
    resp = requests.post(f"{base_url}/checkout", json=cart)
    assert resp.status_code == 200, "结算接口应返回200"
    data = resp.json()
    assert data["total"] == 12.0
    assert data["discount"] == 0.0
    assert data["payable"] == 12.0
    print("无优惠券结算测试通过: ", data)

    # 测试2：使用优惠券
    cart = {
        "items": [
            {"name": "apple", "price": 3.0, "quantity": 4},
            {"name": "banana", "price": 2.5, "quantity": 2}
        ],
        "coupon": "DISCOUNT10"
    }
    resp = requests.post(f"{base_url}/checkout", json=cart)
    assert resp.status_code == 200
    data = resp.json()
    assert data["total"] == 17.0
    assert data["discount"] == 1.7
    assert data["payable"] == 15.3
    print("有优惠券结算测试通过: ", data)

finally:
    # 关闭 Flask 进程
    flask_process.send_signal(signal.CTRL_BREAK_EVENT)
    flask_process.wait()
