import pytest
from fastapi.testclient import TestClient
from app.api import app

client = TestClient(app)

def test_login_success():
    r = client.post("/login", json={"username":"alice","password":"Alice@1234"})
    assert r.status_code == 200
    assert r.json()["message"] == "Login success"

def test_login_unauthorized_wrong_pwd():
    r = client.post("/login", json={"username":"alice","password":"Wrong@123"})
    assert r.status_code == 401

def test_login_unauthorized_weak_pwd():
    r = client.post("/login", json={"username":"alice","password":"alice123"})
    assert r.status_code == 401
