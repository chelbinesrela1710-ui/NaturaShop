from flask import Flask, request, jsonify
import sqlite3
import os

app = Flask(__name__)


def init_db():
    os.makedirs("data", exist_ok=True)

    conn = sqlite3.connect("data/notifications.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS notifications (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            message TEXT
        )
    """)

    conn.commit()
    conn.close()


@app.route("/")
def home():
    return jsonify({
        "service": "Notifications",
        "status": "Running"
    })


@app.route("/notify", methods=["POST"])
def notify():
    data = request.get_json()

    if not data:
        return jsonify({"error": "No notification data"}), 400

    message = data.get("message")

    conn = sqlite3.connect("data/notifications.db")
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO notifications (message) VALUES (?)",
        (message,)
    )

    notification_id = cursor.lastrowid

    conn.commit()
    conn.close()

    return jsonify({
        "id": notification_id,
        "message": message
    }), 201


@app.route("/notifications", methods=["GET"])
def get_notifications():
    conn = sqlite3.connect("data/notifications.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM notifications")
    rows = cursor.fetchall()

    conn.close()

    notifications = [
        {"id": row[0], "message": row[1]}
        for row in rows
    ]

    return jsonify(notifications)


if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", port=8002)
