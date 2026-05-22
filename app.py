from flask import Flask, request, jsonify

app = Flask(__name__)

# --- Fake Data ---
USERS = {"irene@test.com": "password123"}
PRODUCTS = [
    {"id": 1, "name": "Wireless Mouse", "price": 25.99, "stock": 10, "category": "Electronics"},
    {"id": 2, "name": "Notebook", "price": 4.99, "stock": 0, "category": "Stationery"},
    {"id": 3, "name": "USB Hub", "price": 15.49, "stock": 5, "category": "Electronics"},
]
ORDERS = {
    "ORD001": {"status": "delivered", "items": ["Wireless Mouse"]},
    "ORD002": {"status": "cancelled", "items": ["Notebook"]},
}
cart = []
tokens = {}

# --- Auth ---
@app.route("/auth/login", methods=["POST"])
def login():
    data = request.get_json()
    email = data.get("email", "")
    password = data.get("password", "")

    if not email or not password:
        return jsonify({"error": "Email and password are required"}), 400
    if email not in USERS:
        return jsonify({"error": "User not found"}), 404
    if USERS[email] != password:
        return jsonify({"error": "Invalid password"}), 401

    token = "fake-token-abc123"
    tokens[token] = email
    return jsonify({"token": token, "message": "Login successful"}), 200

# --- Products ---
@app.route("/products", methods=["GET"])
def get_products():
    category = request.args.get("category")
    if category:
        filtered = [p for p in PRODUCTS if p["category"].lower() == category.lower()]
        return jsonify(filtered), 200
    return jsonify(PRODUCTS), 500

@app.route("/products/<int:product_id>", methods=["GET"])
def get_product(product_id):
    product = next((p for p in PRODUCTS if p["id"] == product_id), None)
    if not product:
        return jsonify({"error": "Product not found"}), 404
    return jsonify(product), 200

# --- Cart ---
@app.route("/cart/add", methods=["POST"])
def add_to_cart():
    data = request.get_json()
    product_id = data.get("product_id")
    token = request.headers.get("Authorization")

    if token not in tokens:
        return jsonify({"error": "Unauthorized"}), 401

    product = next((p for p in PRODUCTS if p["id"] == product_id), None)
    if not product:
        return jsonify({"error": "Product not found"}), 404
    if product["stock"] == 0:
        return jsonify({"error": "Product out of stock"}), 400

    cart.append(product)
    return jsonify({"message": f"{product['name']} added to cart", "cart": cart}), 200

# --- Checkout ---
@app.route("/orders/checkout", methods=["POST"])
def checkout():
    data = request.get_json()
    token = request.headers.get("Authorization")

    if token not in tokens:
        return jsonify({"error": "Unauthorized"}), 401
    if not cart:
        return jsonify({"error": "Cart is empty"}), 400
    if not data.get("payment_method"):
        return jsonify({"error": "Payment method required"}), 400

    cart.clear()
    return jsonify({"message": "Order placed successfully", "order_id": "ORD003"}), 201

# --- Orders ---
@app.route("/orders/<order_id>", methods=["GET"])
def get_order(order_id):
    token = request.headers.get("Authorization")
    if token not in tokens:
        return jsonify({"error": "Unauthorized"}), 401

    order = ORDERS.get(order_id)
    if not order:
        return jsonify({"error": "Order not found"}), 404
    return jsonify(order), 200

if __name__ == "__main__":
    app.run(debug=True)