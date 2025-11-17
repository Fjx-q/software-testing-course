# test_slugify_examples.py
from slugify import slugify


def test_slugify_simple_ascii():
    """
    场景1：普通英文字符串
    分支覆盖：
    - allow_unicode 使用默认值 False
    - 非空字符串，走正常转换流程
    预期：全部转为小写，空格变为短横线
    """
    result = slugify("Hello World")
    assert result == "hello-world"


def test_slugify_allow_unicode_true():
    """
    场景2：包含中文，且允许 Unicode
    分支覆盖：
    - allow_unicode=True 分支
    - 保留中文字符，而不是强制转 ASCII
    预期：中文保留，空格变为短横线
    """
    result = slugify("你好 世界", allow_unicode=True)
    assert result == "你好-世界"


def test_slugify_empty_string():
    """
    场景3：空字符串
    分支覆盖：
    - 输入为空时的处理分支（通常直接返回空字符串）
    预期：返回空字符串
    """
    result = slugify("")
    assert result == ""
