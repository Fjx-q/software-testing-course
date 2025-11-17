import requests

base_url = "http://127.0.0.1:5000"  # Flask服务假定运行在本地5000端口

# 1. 测试用户注册接口
reg_data = {"username": "alice", "password": "12345"}
resp = requests.post(f"{base_url}/register", json=reg_data)
assert resp.status_code == 201, "注册接口应返回201状态码"
result = resp.json()
assert result.get("username") == "alice", "响应JSON应包含注册用户名"
print("注册接口测试通过: ", result)

# 2. 测试登录接口 - 正确的用户名密码
login_data = {"username": "alice", "password": "12345"}
resp = requests.post(f"{base_url}/login", json=login_data)
assert resp.status_code == 200, "登录成功应返回200状态码"
assert "欢迎" in resp.json().get("message", ""), "登录成功响应消息不正确"
print("登录接口测试通过: ", resp.json())

# 3. 测试登录接口 - 错误的密码
login_data_wrong = {"username": "alice", "password": "wrongpwd"}
resp = requests.post(f"{base_url}/login", json=login_data_wrong)
assert resp.status_code == 401, "密码错误应返回401状态码"
print("登录错误密码测试通过")

# 4. 测试获取用户信息接口
resp = requests.get(f"{base_url}/user/alice")
assert resp.status_code == 200, "获取已存在用户应返回200"
assert resp.json().get("username") == "alice", "返回的用户信息不正确"
print("获取用户信息接口测试通过")
