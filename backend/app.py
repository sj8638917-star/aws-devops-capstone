from flask import Flask, jsonify
from flask_mysqldb import MySQL
from dotenv import load_dotenv
import os

load_dotenv()

app = Flask(__name__)

# MySQL Configuration
app.config["MYSQL_HOST"] = os.getenv("DB_HOST")
app.config["MYSQL_USER"] = os.getenv("DB_USER")
app.config["MYSQL_PASSWORD"] = os.getenv("DB_PASSWORD")
app.config["MYSQL_DB"] = os.getenv("DB_NAME")
app.config["MYSQL_PORT"] = int(os.getenv("DB_PORT", 3306))

mysql = MySQL(app)


@app.route("/")
def home():
    return jsonify({
        "message": "Welcome to Enterprise E-Commerce Platform",
        "status": "Success",
        "project": "AWS DevOps Capstone"
    })


@app.route("/health")
def health():
    return jsonify({
        "status": "Healthy",
        "service": "Flask Backend"
    })


@app.route("/products")
def get_products():
    try:
        cursor = mysql.connection.cursor()
        cursor.execute(
            "SELECT product_id, product_name, price, category, stock FROM products"
        )
        rows = cursor.fetchall()
        cursor.close()

        products = []

        for row in rows:
            products.append({
                "product_id": row[0],
                "product_name": row[1],
                "price": float(row[2]),
                "category": row[3],
                "stock": row[4]
            })

        return jsonify(products)

    except Exception as error:
        return jsonify({"error": "Database connection failed"}), 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)