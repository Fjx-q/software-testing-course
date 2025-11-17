# SQL 注入测试命令记录

## 一、测试目标接口

本次安全性测试的目标是课程项目中的用户登录与注册接口：

- POST /login
- POST /register（如有）

这两个接口都属于典型的高风险点：在真实项目中通常会访问数据库，并处理用户名和密码等敏感信息，因此需要重点关注其是否存在 SQL 注入风险。

## 二、测试工具与环境

- 安全测试工具：SQLMap（从 GitHub 下载源码，通过 `python sqlmap.py` 方式运行）
- 操作系统：Windows 10
- 开发语言与框架：Python + Flask
- 服务运行地址：`http://127.0.0.1:5000`
- 接口请求体格式：JSON（`Content-Type: application/json`）

后端代码中使用 `request.get_json()` 解析请求体，因此在 SQLMap 中需要通过 `--data` 和 `--headers` 显式指定 JSON 请求数据和请求头。

## 三、实际执行命令

### 1. /login 接口（POST JSON）

目标：检测登录接口 `/login` 在处理用户名和密码时是否存在 SQL 注入风险。

在 `C:\Users\Jeason\Desktop\软件测试\sqlmap-master\sqlmap-master` 目录下执行：

```bash
python sqlmap.py -u "http://127.0.0.1:5000/login" --data='{"username":"admin","password":"123456"}' --headers="Content-Type: application/json" --batch --level=2 --risk=1 --dbs
```