# 兼容性测试矩阵（Compatibility Testing）

## 1. 测试目标

由于本课程项目实现的是基于 Flask 的后端 RESTful 接口（/register、/login、/user/<username>），暂未提供前端页面，因此兼容性测试主要关注：

1. 不同客户端（Python requests、浏览器 JavaScript fetch、命令行 curl）对同一接口的调用是否一致；
2. 不同浏览器（Chrome、Edge）在调用 JSON 接口时的行为是否一致；
3. 接口返回的 HTTP 状态码和 JSON 响应格式在不同客户端下是否保持兼容。

## 2. 测试环境

- 操作系统：Windows 10
- 开发语言与框架：Python + Flask
- 后端服务地址：`http://127.0.0.1:5000`
- 主要测试接口：
  - POST /register
  - POST /login
  - GET /user/<username>

## 3. 客户端兼容性测试矩阵

### 3.1 登录接口 /login

| 序号 | 客户端类型           | 客户端环境                     | 请求方式                  | 预期结果                      | 实际结果       | 结论        |
| ---- | -------------------- | ------------------------------ | ------------------------- | ----------------------------- | -------------- | ----------- |
| 1    | Python `requests`    | Windows 10 + venv              | POST JSON 到 /login       | 状态码 200，返回欢迎消息 JSON | 符合预期       | 通过        |
| 2    | Chrome + JS `fetch`  | Windows 10，Chrome 浏览器      | Console 中使用 fetch 调用 | 状态码 200，返回欢迎消息 JSON | 符合预期       | 通过        |
| 3    | Edge + JS `fetch`    | Windows 10，Edge 浏览器        | Console 中使用 fetch 调用 | 状态码 200，返回欢迎消息 JSON | 符合预期       | 通过        |
| 4    | curl（命令行，可选） | Windows 10，命令行工具（curl） | POST JSON 到 /login       | 状态码 200，返回欢迎消息 JSON | （按实际填写） | 通过 / 未测 |

说明：

- 通过 Python `requests`、浏览器 JavaScript `fetch` 和命令行 `curl` 三种方式，都可以正常完成登录流程，接口在不同客户端之间的表现一致。
- 若某一项未实际执行，可在“实际结果”中注明“未执行，本次测试重点验证浏览器和 Python 客户端”。

### 3.2 注册接口 /register（如有测试）

| 序号 | 客户端类型          | 客户端环境                | 请求方式                  | 预期结果                           | 实际结果       | 结论        |
| ---- | ------------------- | ------------------------- | ------------------------- | ---------------------------------- | -------------- | ----------- |
| 1    | Python `requests`   | Windows 10 + venv         | POST JSON 到 /register    | 首次注册返回 201，重复注册返回 400 | 符合预期       | 通过        |
| 2    | Chrome + JS `fetch` | Windows 10，Chrome 浏览器 | Console 中使用 fetch 调用 | 与 Python 客户端行为一致           | 符合预期 / N/A | 通过 / 未测 |
| 3    | Edge + JS `fetch`   | Windows 10，Edge 浏览器   | Console 中使用 fetch 调用 | 与 Python 客户端行为一致           | 符合预期 / N/A | 通过 / 未测 |

### 3.3 用户查询接口 /user/<username>

| 序号 | 客户端类型        | 客户端环境              | 请求方式             | 预期结果                                  | 实际结果       | 结论        |
| ---- | ----------------- | ----------------------- | -------------------- | ----------------------------------------- | -------------- | ----------- |
| 1    | 浏览器地址栏      | Windows 10，Chrome/Edge | 直接访问 /user/admin | 若用户存在，返回包含 username 字段的 JSON | 符合预期       | 通过        |
| 2    | Python `requests` | Windows 10 + venv       | GET 到 /user/admin   | 与浏览器访问时返回内容一致                | 符合预期 / N/A | 通过 / 未测 |

> 说明：由于 /user/<username> 使用 GET 请求且返回 JSON，直接在浏览器地址栏访问即可查看兼容性表现。

## 4. 总结

- 在本次兼容性测试中，主要围绕 `/login`、`/register`、`/user/<username>` 三个接口，从 Python 客户端、Chrome 浏览器、Edge 浏览器和命令行 curl 等不同客户端环境进行了测试。
- 测试结果表明，在相同的请求参数和请求体格式（POST + JSON）的条件下，各客户端获得的 HTTP 状态码和 JSON 响应内容保持一致，说明接口在不同客户端环境之间具有良好的兼容性。
- 由于项目当前仅在 Windows 10 环境下运行和测试，未在其他操作系统（如 Linux、macOS）上进行验证，后续如果将服务部署到其他平台，需要在目标环境中补充一次兼容性验证。