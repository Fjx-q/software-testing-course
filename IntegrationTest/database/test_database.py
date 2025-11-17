import os, requests

base_url = "http://127.0.0.1:5001"  # 假定Flask应用运行在本地5001端口

# 删除表中已有数据，而不是删除整个文件
import sqlite3

# 初始化数据库和表结构
conn = sqlite3.connect("data.db")
cur = conn.cursor()
cur.execute('''
    CREATE TABLE IF NOT EXISTS items (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL
    )
''')
conn.commit()
conn.close()


# 1. 测试创建 Item
new_item = {"name": "TestItem"}
resp = requests.post(f"{base_url}/items", json=new_item)
assert resp.status_code == 201, "创建Item应返回201"
item_data = resp.json()
assert item_data.get("id") is not None, "响应应包含新Item的id"
assert item_data.get("name") == "TestItem", "响应应包含提交的name"
item_id = item_data["id"]
print(f"创建Item成功 (id={item_id})")

# 2. 测试获取已创建的 Item
resp = requests.get(f"{base_url}/items/{item_id}")
assert resp.status_code == 200, "获取存在的Item应返回200"
assert resp.json().get("name") == "TestItem", "获取的Item名称应为TestItem"
print("获取Item接口测试通过: ", resp.json())

# 3. 测试删除 Item
resp = requests.delete(f"{base_url}/items/{item_id}")
assert resp.status_code == 200, "删除存在的Item应返回200"
del_msg = resp.json().get("message")
assert del_msg == "删除成功", "删除接口应返回成功消息"
print("删除Item接口测试通过")

# 4. 测试获取已删除的 Item
resp = requests.get(f"{base_url}/items/{item_id}")
assert resp.status_code == 404, "获取已删除的Item应返回404"
print("删除后获取Item返回404测试通过")
