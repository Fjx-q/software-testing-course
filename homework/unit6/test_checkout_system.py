# test_checkout_system.py
import requests

BASE_URL = "http://127.0.0.1:5000"


def test_checkout_single_item():
    """TC01：单个商品，正常结算"""
    payload = {
        "items": [
            {"price": 10, "quantity": 2}
        ]
    }
    resp = requests.post(f"{BASE_URL}/checkout", json=payload)
    assert resp.status_code == 200

    data = resp.json()
    assert data["status"] == "ok"
    assert data["total"] == 20


def test_checkout_multiple_items():
    """TC02：多个商品，正常结算"""
    payload = {
        "items": [
            {"price": 10, "quantity": 2},
            {"price": 5, "quantity": 1}
        ]
    }
    resp = requests.post(f"{BASE_URL}/checkout", json=payload)
    assert resp.status_code == 200

    data = resp.json()
    assert data["status"] == "ok"
    assert data["total"] == 25


def test_checkout_empty_cart_list():
    """TC03：空购物车（items=[]）"""
    payload = {
        "items": []
    }
    resp = requests.post(f"{BASE_URL}/checkout", json=payload)
    assert resp.status_code == 400

    data = resp.json()
    assert data["error"] == "empty cart"


def test_checkout_missing_items_field():
    """TC04：缺少 items 字段"""
    payload = {}  # 不提供 items
    resp = requests.post(f"{BASE_URL}/checkout", json=payload)
    assert resp.status_code == 400

    data = resp.json()
    assert data["error"] == "empty cart"


def test_checkout_quantity_zero():
    """TC05：数量为 0 的商品"""
    payload = {
        "items": [
            {"price": 10, "quantity": 0}
        ]
    }
    resp = requests.post(f"{BASE_URL}/checkout", json=payload)
    assert resp.status_code == 200

    data = resp.json()
    assert data["status"] == "ok"
    assert data["total"] == 0
