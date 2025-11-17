import sqlite3
from flask import Flask, request, jsonify, g, abort

app = Flask(__name__)
DB_FILE = "test.db"

# 数据库初始化：创建items表
def init_db():
    conn = sqlite3.connect(DB_FILE)
    cur = conn.cursor()
    # 创建表 items(id 主键, name 文本)
    cur.execute("CREATE TABLE IF NOT EXISTS items (id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT)")
    conn.commit()
    conn.close()

init_db()  # 应用启动时初始化数据库

# 辅助函数：获取数据库连接（每个请求使用g保存）
def get_db_conn():
    if 'db_conn' not in g:
        g.db_conn = sqlite3.connect(DB_FILE)
    return g.db_conn

@app.teardown_appcontext
def close_db(exception):
    # 请求结束时关闭数据库连接
    conn = g.pop('db_conn', None)
    if conn:
        conn.close()

@app.route('/items', methods=['POST'])
def create_item():
    data = request.get_json()
    name = data.get('name')
    if not name:
        abort(400, description="需要提供name字段")
    conn = get_db_conn()
    cur = conn.cursor()
    cur.execute("INSERT INTO items (name) VALUES (?)", (name,))
    conn.commit()
    item_id = cur.lastrowid
    # 返回新创建项的ID和名称
    return jsonify({"id": item_id, "name": name}), 201

@app.route('/items/<int:item_id>', methods=['GET'])
def get_item(item_id):
    conn = get_db_conn()
    cur = conn.cursor()
    cur.execute("SELECT id, name FROM items WHERE id=?;", (item_id,))
    row = cur.fetchone()
    if row:
        item = {"id": row[0], "name": row[1]}
        return jsonify(item), 200
    else:
        abort(404, description="Item不存在")

@app.route('/items/<int:item_id>', methods=['DELETE'])
def delete_item(item_id):
    conn = get_db_conn()
    cur = conn.cursor()
    cur.execute("DELETE FROM items WHERE id=?;", (item_id,))
    conn.commit()
    if cur.rowcount == 0:
        abort(404, description="Item不存在")
    return jsonify({"message": "删除成功", "id": item_id}), 200

if __name__ == "__main__":
    app.run(port=5001)
