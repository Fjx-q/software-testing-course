from flask import Flask, request, jsonify, abort

app = Flask(__name__)

# 初始化一个默认用户
users = {
    "admin": "123456"
}

@app.route('/register', methods=['POST'])
def register():
    data = request.get_json()
    username = data.get('username')
    password = data.get('password')
    if not username or not password:
        abort(400, description="用户名或密码未提供")
    if username in users:
        abort(400, description="用户已存在")
    users[username] = password
    return jsonify({"message": "注册成功", "username": username}), 201

@app.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    username = data.get('username')
    password = data.get('password')
    if username not in users or users[username] != password:
        abort(401, description="用户名或密码错误")
    return jsonify({"message": f"欢迎,{username}"}), 200

@app.route('/user/<username>', methods=['GET'])
def get_user(username):
    if username not in users:
        abort(404, description="用户不存在")
    return jsonify({"username": username}), 200
@app.route('/login_page', methods=['GET'])

def login_page():
    return '''
<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <title>登录页面</title>
</head>
<body>
    <h1>用户登录</h1>
    <form id="login-form">
        <label for="username">用户名：</label>
        <input type="text" id="username" name="username"><br><br>
        <label for="password">密码：</label>
        <input type="password" id="password" name="password"><br><br>
        <button type="submit" id="login-btn">登录</button>
    </form>
    <p id="login-result"></p>

    <script>
        const form = document.getElementById('login-form');
        const result = document.getElementById('login-result');

        form.addEventListener('submit', async function (e) {
            e.preventDefault();

            const username = document.getElementById('username').value;
            const password = document.getElementById('password').value;

            try {
                const response = await fetch('/login', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json'
                    },
                    body: JSON.stringify({ username, password })
                });

                const data = await response.json();
                if (response.ok) {
                    result.textContent = data.message;
                } else {
                    result.textContent = data.description || data.message || '登录失败';
                }
            } catch (err) {
                result.textContent = '请求异常：' + err;
            }
        });
    </script>
</body>
</html>
    '''


if __name__ == "__main__":
    app.run(port=5000)
