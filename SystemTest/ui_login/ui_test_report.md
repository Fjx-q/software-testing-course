# Web 登录功能全流程测试报告

## 1. 测试对象与目标

测试对象：课程项目中的 Flask Web 登录页面 `/login_page` 及其背后的登录接口 `/login`。

测试目标：
- 验证登录功能在正常和异常输入情况下的行为是否符合预期；
- 使用 Selenium 对登录页面进行自动化回归测试；
- 将测试发现的问题通过 GitHub Issue 进行缺陷管理；
- 使用 pytest-html 生成可视化测试报告，作为测试执行证据。

## 2. 测试环境

- 操作系统：Windows 10
- 浏览器：Chrome / Edge（Selenium 默认启动 Chrome）
- 开发语言与框架：Python + Flask
- 测试框架：pytest
- UI 自动化工具：Selenium WebDriver
- 测试报告工具：pytest-html
- 被测页面地址：`http://127.0.0.1:5000/login_page`

## 3. 功能测试用例概述

本次主要针对登录功能设计了以下几类用例：

- 登录成功（已有用户 + 正确密码）
- 密码错误
- 用户不存在
- 用户名为空
- 密码为空

详细用例设计参见结课报告 2.3 章节中的“Web 登录功能测试用例表”。

## 4. 自动化测试实现

自动化测试脚本位于：

- `SystemTest/ui_login/test_login_ui.py`

主要特点：

- 使用 pytest + Selenium，编写了 5 个自动化用例，对应手工测试用例 TC01 ~ TC05；
- 使用 pytest 的 fixture 管理 WebDriver 的启动和关闭；
- 封装了 `do_login(driver, username, password)` 函数，简化不同用例下的登录操作；
- 通过检查页面元素 `id="login-result"` 的文本内容判断用例是否通过。

## 5. 测试执行与结果

在 Flask 应用启动的前提下，在 `SystemTest/ui_login` 目录中执行：

```bash
pytest test_login_ui.py --html=login_ui_report.html --self-contained-html
```