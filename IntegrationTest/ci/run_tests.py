import subprocess, sys

# 定义待测试的服务及其脚本列表
services = [
    {"name": "RESTful API接口", "app": "rest_api/app.py", "test": "rest_api/test_rest_api.py"},
    {"name": "数据库集成接口", "app": "database/app.py", "test": "database/test_database.py"},
    {"name": "Checkout微服务接口", "app": "checkout/app.py", "test": "checkout/test_checkout.py"}
]

all_passed = True
results = []

for svc in services:
    name = svc["name"]
    app_file = svc["app"]
    test_file = svc["test"]
    print(f"启动服务: {name} ...")
    # 启动服务进程
    service_proc = subprocess.Popen([sys.executable, app_file])
    try:
        # 执行测试脚本
        subprocess.run([sys.executable, test_file], check=True)
        results.append(f"{name}: 测试通过")
    except subprocess.CalledProcessError:
        all_passed = False
        results.append(f"{name}: **测试未通过**")
    finally:
        # 停止服务进程
        service_proc.terminate()
        service_proc.wait()

print("\n====== 测试结果汇总 ======")
for line in results:
    print(line)
if not all_passed:
    sys.exit(1)  # 若有失败，用非零退出码表示CI失败
