
from flask import Flask, request, jsonify
import sqlite3
import os

app = Flask(__name__)


def init_db():
    os.makedirs("data", exist_ok=True)

    conn = sqlite3.connect("data/products.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS products (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nom TEXT,
            prix REAL
        )
    """)

    cursor.execute("SELECT COUNT(*) FROM products")

    if cursor.fetchone()[0] == 0:
        cursor.executemany(
            "INSERT INTO products (nom, prix) VALUES (?, ?)",
            [
                ("Huile d'argan", 25),
                ("Savon naturel", 12),
                ("Huile essentielle", 18)
            ]
        )

    conn.commit()
    conn.close()


@app.route("/")
def accueil():
    return jsonify({
        "message": "Bienvenue dans NaturaShop !",
        "service": "Catalogue"
    })


@app.route("/products", methods=["GET"])
def produits():
    conn = sqlite3.connect("data/products.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM products")
    rows = cursor.fetchall()

    conn.close()

    products = [
        {"id": row[0], "nom": row[1], "prix": row[2]}
        for row in rows
    ]

    return jsonify(products)


@app.route("/products", methods=["POST"])
def ajouter_produit():
    data = request.get_json()

    if not data:
        return jsonify({"error": "No product data"}), 400

    nom = data.get("nom")
    prix = data.get("prix")

    conn = sqlite3.connect("data/products.db")
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO products (nom, prix) VALUES (?, ?)",
        (nom, prix)
    )

    product_id = cursor.lastrowid

    conn.commit()
    conn.close()

    return jsonify({
        "id": product_id,
        "nom": nom,
        "prix": prix
    }), 201


if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", port=8000)
