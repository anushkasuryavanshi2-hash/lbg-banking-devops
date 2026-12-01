from flask import Flask, jsonify
from db import get_db_connection

app = Flask(__name__)


@app.route("/")
def home():
    return jsonify({
        "service": "Customer Service",
        "status": "running"
    })


@app.route("/customers")
def customers():
    conn = None
    cursor = None

    try:
        conn = get_db_connection()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT CustomerID, CustomerCode, FullName, Email
            FROM Customers
        """)

        rows = cursor.fetchall()

        customer_list = []

        for row in rows:
            customer_list.append({
                "id": row.CustomerID,
                "customer_code": row.CustomerCode,
                "name": row.FullName,
                "email": row.Email
            })

        return jsonify({
            "customers": customer_list
        })

    except Exception:
        app.logger.exception("Failed to retrieve customers")
        return jsonify({
            "error": "Unable to retrieve customer records"
        }), 500

    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)