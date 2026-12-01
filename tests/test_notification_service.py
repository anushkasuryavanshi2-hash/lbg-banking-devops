
import sys
from pathlib import Path

SERVICE_PATH = Path(__file__).resolve().parent.parent / "notification-service"

if str(SERVICE_PATH) not in sys.path:
    sys.path.insert(0, str(SERVICE_PATH))

sys.modules.pop("app", None)
sys.modules.pop("db", None)

from app import app


def test_notification_service_health():
    client = app.test_client()

    response = client.get("/")

    assert response.status_code == 200

    data = response.get_json()

    assert data["service"] == "Notification Service"
    assert data["status"] == "running"
