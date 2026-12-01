
from flask import Flask, jsonify
from db import get_db_connection

app = Flask(__name__)


@app.route("/")
def home():
    return jsonify({
        "service": "Notification Service",
        "status": "running"
    })


@app.route("/notifications")
def notifications():
    conn = None

    try:
        conn = get_db_connection()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT NotificationID, NotificationCode, CustomerCode,
                   Message, NotificationStatus
            FROM Notifications
        """)

        rows = cursor.fetchall()

        notification_list = []

        for row in rows:
            notification_list.append({
                "id": row.NotificationID,
                "notification_id": row.NotificationCode,
                "customer_code": row.CustomerCode,
                "message": row.Message,
                "status": row.NotificationStatus
            })

        cursor.close()

        return jsonify({
            "notifications": notification_list
        })

    except Exception:
        app.logger.exception("Failed to retrieve notifications")
        return jsonify({
            "error": "Unable to retrieve notification records"
        }), 500

    finally:
        if conn:
            conn.close()


@app.route("/notifications/<notification_id>")
def notification(notification_id):
    conn = None

    try:
        conn = get_db_connection()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT NotificationID, NotificationCode, CustomerCode,
                   Message, NotificationStatus
            FROM Notifications
            WHERE NotificationCode = ?
        """, notification_id)

        row = cursor.fetchone()
        cursor.close()

        if row is None:
            return jsonify({
                "error": "Notification not found"
            }), 404

        return jsonify({
            "id": row.NotificationID,
            "notification_id": row.NotificationCode,
            "customer_code": row.CustomerCode,
            "message": row.Message,
            "status": row.NotificationStatus
        })

    except Exception:
        app.logger.exception("Failed to retrieve notification")
        return jsonify({
            "error": "Unable to retrieve notification record"
        }), 500

    finally:
        if conn:
            conn.close()


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5003)
