
from flask import Flask, jsonify
from db import get_db_connection

app = Flask(__name__)


@app.route("/")
def home():
    return jsonify({
        "service": "Payment Service",
        "status": "running"
    })


@app.route("/payments")
def payments():
    conn = None

    try:
        conn = get_db_connection()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT PaymentID, PaymentCode, AccountNumber,
                   Amount, PaymentStatus
            FROM Payments
        """)

        rows = cursor.fetchall()

        payment_list = []

        for row in rows:
            payment_list.append({
                "id": row.PaymentID,
                "payment_id": row.PaymentCode,
                "account_number": row.AccountNumber,
                "amount": float(row.Amount),
                "status": row.PaymentStatus
            })

        cursor.close()

        return jsonify({
            "payments": payment_list
        })

    except Exception:
        app.logger.exception("Failed to retrieve payments")
        return jsonify({
            "error": "Unable to retrieve payment records"
        }), 500

    finally:
        if conn:
            conn.close()


@app.route("/payments/<payment_id>")
def payment(payment_id):
    conn = None

    try:
        conn = get_db_connection()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT PaymentID, PaymentCode, AccountNumber,
                   Amount, PaymentStatus
            FROM Payments
            WHERE PaymentCode = ?
        """, payment_id)

        row = cursor.fetchone()
        cursor.close()

        if row is None:
            return jsonify({
                "error": "Payment not found"
            }), 404

        return jsonify({
            "id": row.PaymentID,
            "payment_id": row.PaymentCode,
            "account_number": row.AccountNumber,
            "amount": float(row.Amount),
            "status": row.PaymentStatus
        })

    except Exception:
        app.logger.exception("Failed to retrieve payment")
        return jsonify({
            "error": "Unable to retrieve payment record"
        }), 500

    finally:
        if conn:
            conn.close()


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5002)
