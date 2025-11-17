import time
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

BASE_URL = "http://127.0.0.1:5000/login_page"


@pytest.fixture
def driver():
    """使用 webdriver-manager 自动安装并启动 ChromeDriver"""
    # 可选：如果你不想弹出浏览器窗口，可以打开无头模式
    # options = webdriver.ChromeOptions()
    # options.add_argument("--headless=new")
    # service = Service(ChromeDriverManager().install())
    # driver = webdriver.Chrome(service=service, options=options)

    # 正常显示浏览器窗口的版本：
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service)

    driver.implicitly_wait(3)   # 隐式等待，最多等 3 秒
    yield driver
    driver.quit()


def do_login(driver, username, password):
    """打开登录页，输入账号密码，返回页面上的结果文本"""
    driver.get(BASE_URL)

    username_input = driver.find_element(By.ID, "username")
    password_input = driver.find_element(By.ID, "password")
    login_button = driver.find_element(By.ID, "login-btn")

    username_input.clear()
    password_input.clear()

    username_input.send_keys(username)
    password_input.send_keys(password)

    login_button.click()

    # 等待后端响应 & 页面更新
    time.sleep(1)

    result_text = driver.find_element(By.ID, "login-result").text
    return result_text


def test_login_success(driver):
    """TC01：登录成功"""
    result = do_login(driver, "admin", "123456")
    assert "欢迎,admin" in result


def test_login_wrong_password(driver):
    """TC02：密码错误"""
    result = do_login(driver, "admin", "111111")
    assert "用户名或密码错误" in result


def test_login_user_not_exists(driver):
    """TC03：用户不存在"""
    result = do_login(driver, "test999", "123456")
    assert "用户名或密码错误" in result


def test_login_empty_username(driver):
    """TC04：用户名为空"""
    result = do_login(driver, "", "123456")
    # 根据你后端返回的具体信息调整断言
    assert ("未提供" in result) or ("用户名或密码未提供" in result)


def test_login_empty_password(driver):
    """TC05：密码为空"""
    result = do_login(driver, "admin", "")
    assert ("未提供" in result) or ("用户名或密码未提供" in result)
