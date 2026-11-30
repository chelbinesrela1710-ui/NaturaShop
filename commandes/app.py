

from flask import Flask, request, jsonify
import requests
import sqlite3

app = Flask(__name__)


def init_db():
    conn = sqlite3.connect("orders.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS orders (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            product TEXT,
            quantity INTEGER
        )
    """)

    conn.commit()
    conn.close()


@app.route("/")
def home():
    return jsonify({"service": "Commandes", "status": "Running"})


@app.route("/orders", methods=["POST"])
def create_order():
    data = request.get_json()

    if not data:
        return jsonify({"error": "No order data"}), 400

    product = data.get("product")
    quantity = data.get("quantity")

    conn = sqlite3.connect("orders.db")
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO orders (product, quantity) VALUES (?, ?)",
        (product, quantity)
    )

    order_id = cursor.lastrowid
    conn.commit()
    conn.close()

    try:
        response = requests.post(
            "http://notifications:8002/notify",
            json={"message": "Nouvelle commande reçue"}
        )
        notification = response.json()
    except requests.exceptions.RequestException:
        notification = {"error": "Notification service unavailable"}

    return jsonify({
        "order": {
            "id": order_id,
            "product": product,
            "quantity": quantity
        },
        "notification": notification
    }), 201


@app.route("/orders", methods=["GET"])
def get_orders():
    conn = sqlite3.connect("orders.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM orders")
    rows = cursor.fetchall()

    conn.close()

    orders = [
        {"id": row[0], "product": row[1], "quantity": row[2]}
        for row in rows
    ]

    return jsonify(orders)


if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", port=8001)
