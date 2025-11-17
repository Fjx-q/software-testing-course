import requests

BASE_URL = "http://127.0.0.1:5000"

def test_login():
    resp = requests.post(
        f"{BASE_URL}/login",
        json={"username": "admin", "password": "123456"},
        timeout=3,
    )
    print(resp.status_code, resp.json())

if __name__ == "__main__":
    test_login()
