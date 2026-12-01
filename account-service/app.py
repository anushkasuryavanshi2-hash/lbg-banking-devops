
from flask import Flask, jsonify
from db import get_db_connection

app = Flask(__name__)


@app.route("/")
def home():
    return jsonify({
        "service": "Account Service",
        "status": "running"
    })


@app.route("/accounts")
def accounts():
    conn = None

    try:
        conn = get_db_connection()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT AccountID, AccountNumber, CustomerCode,
                   AccountType, Balance, Currency
            FROM Accounts
        """)

        rows = cursor.fetchall()

        account_list = []

        for row in rows:
            account_list.append({
                "id": row.AccountID,
                "account_id": row.AccountNumber,
                "customer_code": row.CustomerCode,
                "account_type": row.AccountType,
                "balance": float(row.Balance),
                "currency": row.Currency
            })

        cursor.close()

        return jsonify({
            "accounts": account_list
        })

    except Exception:
        app.logger.exception("Failed to retrieve accounts")
        return jsonify({
            "error": "Unable to retrieve account records"
        }), 500

    finally:
        if conn:
            conn.close()


@app.route("/accounts/<account_id>")
def account(account_id):
    conn = None

    try:
        conn = get_db_connection()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT AccountID, AccountNumber, CustomerCode,
                   AccountType, Balance, Currency
            FROM Accounts
            WHERE AccountNumber = ?
        """, account_id)

        row = cursor.fetchone()
        cursor.close()

        if row is None:
            return jsonify({
                "error": "Account not found"
            }), 404

        return jsonify({
            "id": row.AccountID,
            "account_id": row.AccountNumber,
            "customer_code": row.CustomerCode,
            "account_type": row.AccountType,
            "balance": float(row.Balance),
            "currency": row.Currency
        })

    except Exception:
        app.logger.exception("Failed to retrieve account")
        return jsonify({
            "error": "Unable to retrieve account record"
        }), 500

    finally:
        if conn:
            conn.close()


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001)
