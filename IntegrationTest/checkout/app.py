from flask import Flask, request, jsonify, abort

app = Flask(__name__)

@app.route('/checkout', methods=['POST'])
def checkout():
    data = request.get_json()
    if not data or 'items' not in data:
        abort(400, description="请求数据格式不正确")
    items = data['items']
    coupon = data.get('coupon')
    # 计算总价
    total = 0.0
    for item in items:
        price = item.get('price')
        qty = item.get('quantity', 1)
        if price is None:
            abort(400, description="商品缺少价格")
        total += price * qty
    total = round(total, 2)
    # 计算折扣
    discount = 0.0
    if coupon == "DISCOUNT10":
        discount = round(total * 0.10, 2)  # 10%折扣
    payable = round(total - discount, 2)
    result = {"total": total, "discount": discount, "payable": payable}
    return jsonify(result), 200

if __name__ == "__main__":
    app.run(port=5002)
